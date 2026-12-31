# 데이터베이스 설계서 v1.1 — Supabase PostgreSQL (M4)

> **v2.15 기준(2026-12-31)**: MVP 17건, 확정 기술스택·버전, 역할분담 1안, M0~M9, DEL01~04 및 1/4~5 개발·1/6 발표 일정 유지. PC 웹앱의 카메라 감지는 눈 개폐·눈 감김 지속시간만 대상으로 하며 대화·안전 안내 중에도 관찰을 유지함. 실제 설치·제품 동작 검증 및 공동환경 배포는 별도.

> **v2.5 (2026-12-30)** — DEL03 DB 설계서 작성·완료: 저장소·통합 담당. 감지·팀장·프런트·QA 담당 검토, 팀장 최종 승인. 12/31 ERD/DDL 계약, 1/4 적용·적재, 1/5 종료 전 실제 Supabase 검증 및 최종 정리. [확정 책임 및 수용 기준](course-milestones_필수평가과제추적.md).

> **PL-14 (2026-12-29):** **MVP 총 17건 = 사용자 서비스 F번호 13건 + 운영·AI 품질관리 R14~R17 4건.** 모두 P0 필수 구현·QA. 원본 의견 46건(F01~F45+추가 의견 1건)은 역사적 모집단으로 그대로 유지하며, 6개 공통 요구사항과 M0~M9 필수 교육 평가 과제는 MVP 17건에 중복 합산하지 않는다. R14~R17 담당·협조 및 기존 일정의 변경은 없다.

> **TECH-03 (2026-12-29):** A안 기술 선정 승인. 전체 설치 DNS 실패, 실제 연동 미검증. 아래 과거 후보/기술 검토 표현은 선정 결정이 아닌 검증 과제로 읽으며, [TECH-03 기술스택 및 검증 기준](tech-stack_기술스택및검증기준.md)을 기술 결정 최신 기준으로 한다. 배포는 사용자 검증 결과 확인 후 별도 승인. MVP 17건·M0~M9·브랜드·역할·마감 불변.
2026-12-29 논리/물리 설계 후보. DBMS 확정, DDL·권한·연동·성능은 12/31 설계 합의 및 1/4~5 검증. 아래는 제품 DDL 실행본이 아님. 사용자 주행 원본 영상·음성, 인증 정보, 실명·IP 저장 금지; 임의 발급 세션·사용자 ID 최소화.
## 논리 ERD
```mermaid
erDiagram
  SESSION ||--o{ EVENT : observes
  EVENT ||--o{ INTERVENTION : triggers
  SESSION ||--o{ API_REQUEST : relates
  API_ENDPOINT ||--o{ API_REQUEST : classifies
  SESSION ||--o{ LLM_ATTEMPT : optionally
  EVENT ||--o{ LLM_ATTEMPT : optionally
  PROMPT_VERSION ||--o{ LLM_ATTEMPT : prompts
  API_REQUEST ||--o{ LLM_ATTEMPT : correlates
  LLM_ATTEMPT ||--o| OPS_SUMMARY : generates
  OPS_SUMMARY ||--o{ SUMMARY_EVIDENCE : cites
  API_REQUEST ||--o{ SUMMARY_EVIDENCE : references
  EVAL_CASE ||--o{ EVALUATION : defines
  LLM_ATTEMPT ||--o{ EVALUATION : assesses
  API_ENDPOINT ||--o{ STAT_BUCKET : aggregates
```
세션·이벤트·요청 연결은 선택적(NULL 허용); 운영 요약은 사용자 세션 없이 실행 가능. 보존 정책에 따라 참조 삭제/익명화 및 정제 결과 재계산. 요약은 LLM attempt 한 건에 0~1, 빈 기간은 attempt 없이 상태 응답.
## 물리 ERD / 컬럼과 제약 설계
| 테이블(후보) | PK · FK | 물리 필드 및 타입 (필수 외 nullable) | 제약/인덱스 |
| --- | --- | --- | --- |
| sessions | session_id UUID PK | user_ref UUID NULL, started_at timestamptz, ended_at timestamptz NULL, source text | source enum real/synthetic, ended>=started |
| events | event_id UUID PK, session_id FK | observed_at timestamptz, origin text, state text, quality text NULL, signal numeric NULL, source text | idx session/time; origin camera/user_report; camera는 quality 필수, 유효 관찰 signal=눈 감김 지속시간(ms), unavailable signal=NULL; user_report quality/signal=NULL |
| interventions | intervention_id UUID PK, event_id FK | issued_at timestamptz, level smallint, policy_version text, status text | idx event/time; level>=0 |
| api_endpoints | endpoint_id bigint PK | route_template text, method text | UNIQUE(route_template,method) |
| api_requests | request_id UUID PK, endpoint_id FK, session_id FK NULL | started_at timestamptz, status_code smallint, elapsed_ms numeric NULL, traffic_kind text, source text, error_code text NULL, user_ref UUID NULL(세션 없는 요청만) | 100..599; elapsed>=0; idx(started_at,endpoint_id), traffic/source. session 연결 시 user_ref는 sessions에서 조회 |
| prompt_versions | prompt_version_id UUID PK | purpose text, persona_id text NULL, version text, checksum text | unique(purpose,persona_id,version)에서 NULL 처리 합의; ops용 AP 없음 |
| llm_attempts | attempt_id UUID PK, request_id FK NULL, session_id FK NULL, event_id FK NULL, prompt_version_id FK | stage text, scenario_id text NULL, requested_model text, actual_model text NULL, trigger text, started_at timestamptz, latency_ms numeric NULL, status text, redacted_response text NULL, error_code text NULL, input_tokens/output_tokens/total_tokens integer NULL, source text | 각 토큰>=0, attempt 마다 기록; event가 있으면 session_id는 이벤트에서 도출 또는 무결성 제약 |
| ops_summaries | summary_id UUID PK, attempt_id FK NOT NULL UNIQUE | from_ts/to_ts timestamptz, filter_json jsonb, result_json jsonb, status text | from<to; claim/ID 검증 후 저장; 개인정보 없음 |
| summary_evidence | summary_id FK + request_id FK 복합 PK | claim_ref text(복수 claim은 result_json의 연결값) | 요약→요청 참조만, 원문 재복제 안 함 |
| eval_cases | case_id text PK | purpose text, version text, fixture_ref text, expected_json jsonb, rubric_version text | 고정 fixture/정답 버전 불변; 다른 버전은 다른 case ID |
| evaluations | evaluation_id UUID PK, case_id FK, attempt_id FK | experiment_id UUID NULL, phase text NULL, score numeric, safety_pass boolean NULL, evaluator_ref text, evidence_note text, evaluated_at timestamptz | UNIQUE(case,attempt,evaluator); before/after 운영 평가 분리 |
| stat_buckets | bucket_id UUID PK, endpoint_id FK | bucket_start timestamptz, bucket_minutes int, traffic_kind text, source text, clean_rule_version text, request_count int, error_count int, latency_sample_count int, latency_sum_ms numeric | unique(endpoint,bucket_start,bucket_minutes,traffic,source,rule); nonnegative; error/sample<=request. 재계산 upsert |
```mermaid
flowchart LR
  S["sessions PK session_id"] --> E["events PK event_id FK session_id"]
  E --> I["interventions PK intervention_id FK event_id"]
  S -. "nullable FK" .-> R["api_requests PK request_id"]
  EP["api_endpoints PK endpoint_id / unique route+method"] --> R
  EP --> T["stat_buckets PK bucket_id / unique dimensions"]
  R -. "nullable FK" .-> L["llm_attempts PK attempt_id"]
  S -. "nullable FK" .-> L
  E -. "nullable FK" .-> L
  PV["prompt_versions PK prompt_version_id"] --> L
  L --> OS["ops_summaries PK summary_id / unique attempt"]
  OS --> SE["summary_evidence PK summary_id+request_id"]
  R --> SE
  EC["eval_cases PK case_id"] --> EV["evaluations PK evaluation_id"]
  L --> EV
```
## 3정규화·통계 설계 근거
1NF: 단일 원자 필드, 반복 근거 IDs는 연결 테이블; JSON은 평가 정답/요약 출력/필터의 버전 스냅샷(정규화된 원본 ID와 별개)이며 집계 기준 필드는 컬럼. 2NF: 근거 복합 키의 연결 속성은 전체 관계에 종속. 3NF: route+method는 endpoint만, 프롬프트 속성은 prompt_versions만, 평가 정답은 case만; 모델 실제 값은 attempt 속성. 사용자 식별은 세션 관계, event→session 중복 피한다. 요청·LLM 호출은 서로 다른 행/분모, 재시도 별도 attempt. 통계 테이블은 원본 정제에서 유도된 시간/route/traffic/source/규칙 버전별 스냅샷, 엔드포인트 이름 미복제. 요청수, 오류수, 지연 합 및 표본수 저장; 오류율 및 평균은 조회 때 계산. 임의 기간 median/p95는 원본 정제 데이터 재집계(버킷 median 합산 금지). 원본과 집계 재계산 대조. 실제 SQL 파일은 합의 후 sql/에 순번 버전(DDL, 인덱스, 권한/정책, 합성 seed 분리).
## 정제·접근·시험
M2 원본 안전 필드 보존, 필수 request_id/time/method/endpoint/status 결측 격리, latency NULL은 요청수 포함/latency 제외, duplicate 단일 행 idempotent, conflicting duplicate 격리; test/health/admin 기본 제외, source real/synthetic 명시. 정제 규칙 버전 및 제외별 건수 출력. 사용자용 R16 vs M6/7 purpose 분리. DB는 FastAPI만 접근, 최소 권한·RLS/grant 및 서버 권한 검증, service-role 비밀키 GitHub/채팅/Streamlit 전달 금지. 접속 방식/보존 기간/삭제·RLS 승인 전. 테스트: 실제 개발 DB에 합성 데이터 insert, 중복·FK·NULL/0·권한·재시작·집계 검산 및 오류 안내; 적용·실행 전.

### TECH-03 영속성
Supabase가 원본; Redis Streams는 DB 적재 이후 알림용, 재시작/유실 시 DB 재조회. LLM 목적 driver/ops_summary/tts, 실제 모델 및 token usage NULL/0 구분. 계약·DDL 적용·권한·합성 CRUD는 미검증.


### v2.15 데이터 관리 기준
기록은 임의 발급 세션 ID 기준. 얼굴·음성 원본, STT 전문, API 원본 본문·인증 헤더·키·IP 저장 금지. 개인정보 없는 검증 사례 사용, AI 응답 텍스트는 전화번호·이메일 패턴 마스킹 후 저장하며 개인정보가 확인되면 응답 텍스트를 제외하고 호출 정보만 기록. 완전한 익명화나 비식별화 구현을 뜻하지 않음.

## v2.14 적재 및 필터 계약
- origin=camera이면 state=observing/drowsy/unavailable. origin=user_report이면 state=reported_drowsy, quality 및 signal NULL. 직접 호소를 F06 카메라 판단으로 집계하지 않음. source=real/synthetic, traffic_kind=service/test/health/admin과 별개.
- 상태·최근 프레임·turn 세대·경고 latch는 로컬 메모리, 지속 프레임/폴링 응답은 DB에 적재하지 않음. 상태 전환·안전 사건·API 메타데이터·실제 AI 호출만 기록. 세션→이벤트→개입, endpoint/세션→요청→호출→요약·근거 순. 요청 응답 상태 202는 실제 값 그대로 기록; 이후 호출 상태는 별도. 중복 ID 재적재는 멱등, FK 미충족은 대기/제한 큐, 수집 누락 별도 표시.
- stage(stt/reply/ops_summary/tts), purpose(기존 driver/ops_summary/tts)로 구분. STT/reply는 driver, R16은 reply만. 실제 호출마다 별도 attempt, 모델·토큰 미제공 NULL. 합성 실행 범위는 TEST_RUN_ID=전용 synthetic session_id, 관련 요청/호출에도 동일 세션 참조; 실제 원본을 오염시키지 않고 해당 세션만 정리. 합성 입력의 실제 모델 호출은 stage·source로 구분하고 실제 토큰은 그대로 기록.
- OPS04 빈 데이터는 DB 요약 행 없음·공급자 호출 없음, summary_id NULL 응답. Redis 장애는 Supabase 원본 조회 및 갱신 상태 표시. 서버만 DB 접근; RLS/grant와 테스트 권한은 실연동 검증 전.

### 데이터·운영 집계 기준 (v2.15)
- origin=camera: state=observing/drowsy/unavailable. events.signal은 유효 관찰의 눈 감김 지속시간(ms) 한 값만 기록; EAR은 내부 측정값. 감지 불가이면 signal=NULL. origin=user_report: state=reported_drowsy, quality/signal=NULL. 영상·음성 원본 및 STT 전문은 영속 저장하지 않음.
- source=real/synthetic(입력 맥락), traffic_kind=service/test/health/admin(HTTP 요청), origin(안전 사건 원인)을 서로 대체하지 않음. 합성 검증 입력이 실제 공급자 호출을 만들면 실제 attempt 및 공급자 반환 토큰을 기록하고 source=synthetic으로 분류.
- API 미들웨어는 모든 HTTP 요청의 안전한 메타데이터만 기록. HTTP 202는 요청 접수 상태이며 AI 성공/실패 또는 재생 성공이 아님. 실제 공급자 호출 시도별 attempt_id 및 stage(stt/reply/ops_summary/tts), purpose(driver/ops_summary/tts), 상태·요청/실제 모델·반환 usage를 저장; 실패/차단/재시도도 실제 호출이면 기록. request_id가 없는 서버 내부 안전 호출도 조회하며, 발생하지 않은 공급자 호출이나 고정 안내는 가짜 attempt를 만들지 않음.
- 토큰은 공급자 반환 input/output/total을 각각 기록하여 NULL과 실제 0을 구분; 누락 및 관측 건수 표시. 응답·요약 텍스트는 전화번호·이메일 패턴 마스킹, 확인된 개인정보가 있으면 텍스트 제외; STT 전문·원본 요청/응답 본문 저장 금지. 실제 합성·재생 결과 구분.
- A01 API 통계는 기간·경로·source·traffic_kind(기본 real/service); A01 AI 지표 및 A02는 기간·source·stage·purpose·model·AP/PV/status 등 해당 지표 필터만 적용. API 경로·traffic_kind로 request_id=NULL인 호출을 배제하지 않음. API 요청/AI 호출 수·실패 수와 토큰/품질을 분리하고 A01의 R16 AP 비교(2×2×2=8 reply 실제 호출 목표) 및 M6/M7 OPS01~03 개선 전후(6회 실제 호출 목표)도 분리함.
- 요약은 A01의 명시적 실행으로만 요청하고 정제 로그와 근거 ID를 대조; OPS04 빈 결과는 insufficient_data, 요약 행 및 공급자 호출 없음. Supabase가 원본이며 DB commit 후 Redis 알림; Redis 장애 시 DB 직접 조회. 저장 실패는 안전 처리와 분리하고 미적재 표시.

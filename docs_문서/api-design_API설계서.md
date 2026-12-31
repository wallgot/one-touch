# API 설계서 v1.0 — FastAPI 계약 후보 (M0~M5, R14~R17)

> **v2.12 기준(2026-12-31)**: 실내·안전 정차 PC 웹앱, 시작 버튼 후 버튼식 음성 입력(STT/TTS), 문자 입력 대체 없음. STT 실패 시 음성 재질문, 반복 실패 시 대화 보류. 직접 졸음 호소 시 안전 안내 우선(F17/F19/F21/F16), 관찰 기반 F06과 구분. F18 호출어(Wake Word), 주행 중 최소 표시, 모바일 백그라운드·앱 전환 복귀는 후속 개발. MVP 17건·기술스택·M0~M9·역할·WBS 유지.

> **v2.5 (2026-12-30)** — DEL01 API 설계 문서 작성·완료: 저장소·통합 담당. 감지·팀장·프런트·QA 담당 검토, 팀장 최종 승인. 12/31 계약, 1/5 종료 전 실제 OpenAPI·호출 결과와 대조. [확정 책임 및 수용 기준](course-milestones_필수평가과제추적.md).

> **PL-14 (2026-12-29):** **MVP 총 17건 = 사용자 서비스 F번호 13건 + 운영·AI 품질관리 R14~R17 4건.** 모두 P0 필수 구현·QA. 원본 의견 46건(F01~F45+추가 의견 1건)은 역사적 모집단으로 그대로 유지하며, 6개 공통 요구사항과 M0~M9 필수 교육 평가 과제는 MVP 17건에 중복 합산하지 않는다. R14~R17 담당·협조 및 기존 일정의 변경은 없다.

> **TECH-03 (2026-12-29):** A안 기술 선정 승인. 전체 설치 DNS 실패, 실제 연동 미검증. 아래 과거 후보/기술 검토 표현은 선정 결정이 아닌 검증 과제로 읽으며, [TECH-03 기술스택 및 검증 기준](tech-stack_기술스택및검증기준.md)을 기술 결정 최신 기준으로 한다. 배포는 사용자 검증 결과 확인 후 별도 승인. MVP 17건·M0~M9·브랜드·역할·마감 불변.
2026-12-29 설계안. FastAPI/Streamlit/Supabase 확정, 경로·DTO/권한은 12/31 팀 합의, 구현·시험 1/4~5. 실제 /health 초기 연결 외 구현 완료 아님. 서비스 안전 경고는 LLM/DB/로그 실패와 독립.
## 공통 응답 및 오류
UTF-8 JSON, request_id 서버 UUID, UTC ISO8601, 숫자 ms·토큰은 정수/수치, NULL은 미제공/미측정(0과 구분). 요청 correlation은 서버 생성. 서버 발행 임의 발급 session/user ID(선택, 미인증이면 NULL); 승인된 운영자 토큰/로컬 접근 확인, 운영 조회와 사용자 경로 분리. 오류 형식 {"request_id":"uuid","error":{"code":"VALIDATION_ERROR","message":"개인정보를 포함하지 않는 설명"}}; 400 범위/잘못된 조건, 401 미인증, 403 권한, 404 미존재, 422 검증, 429 할당량, 502/503 공급자/DB 장애, 504 타임아웃. 실제 HTTP 상태로 기록; 사용자 안전 경고 우회 방지.
## 사용자·기존 관리자 경로 후보
| Method / Path | 입력 | 출력/책임 | 근거 |
| --- | --- | --- | --- |
| GET /health | 없음 | status/service; 테스트/health 별도 분류 | 기존 구현 |
| POST /sessions | 동의·source | session_id, state, started_at | F01/R01 |
| POST /sessions/{session_id}/observations | event_id, observed_at, signal/quality,state,source | event_id, state; 원본 프레임 미전송 | F01/02/06/15 |
| POST /sessions/{session_id}/events | event_id, state, observed_at, source | intervention_id, warning_level, fixed_message; 즉시 기본 경고(LLM 비의존) | F08/09/11/13/16 |
| POST /sessions/{session_id}/chat | trigger=user/event, event_id?, text?, AP/PV | attempt_id, response_text/status, tts payload 후보; 기본 경고와 별개 | F17/19/20/21 |
| POST /sessions/{session_id}/end | session_id | ended_at, state; 지연 응답 차단·장치 해제 | R07 |
| GET /admin/llm/calls | 기간·purpose·model·AP/PV·trigger·status·cursor | 호출/응답·실제 모델·사용량(메타데이터), 로그 상세 | R14/R17 A02 |
| GET /admin/llm/usage | 기간·purpose·model | input/output/total 관측 누계, 미제공 수, 표본 수 | R15/R17 A01 |
| GET /admin/llm/evaluations | 기간·purpose·AP/PV, case, experiment | 평가 종류·루브릭·점수·근거; 사용자 대화/운영 요약 분리 | R16/R17 A01/A02 |
## M1 미들웨어 계약
모든 서비스 API 요청에서 route template(예: /sessions/{session_id}/chat)·method·status_code·elapsed_ms(단조 시계)·started_at·request_id·pseudonymous user/session·traffic_kind(service/test/health/admin)·source(real/synthetic)·error_code(통제 어휘)를 성공/예외에도 기록한다. 요청/응답 본문·인증 헤더·쿼리 비밀값·IP·얼굴/음성 원본 미수집. 등록되지 않은 경로는 /__unmatched__ 표기. 실제 HTTP 상태와 LLM 오류 분리. 적재 실패는 안전 경고를 막지 않고 제한된 에러/미적재 카운터 및 재시도(같은 request_id 중복 방지). 서버 재시작 후 Supabase 조회 확인. 집계 API/요약 자체 요청은 admin 분류로 기본 서비스 지표의 자기증폭 방지.
## M2 정제; M3 집계
from/to UTC [from,to), 기본 화면 KST. endpoint/method, source, traffic_kind 필터; 기본 service+real, demo/test는 명시 선택. request_id 중복은 1건, 충돌 격리. endpoint·error_code 표준화, 필수 필드 결측은 분석 제외/정제 카운트, latency NULL은 latency 분모 제외. health/admin/test 제외 수 표기, 원본 안전 메타데이터와 정제 규칙 버전 유지.
| Method / Path | 응답 핵심 | 수용 조건 |
| --- | --- | --- |
| GET /admin/stats/usage | count, by_endpoint[{endpoint, count}], denominator, excluded_count, filter | 정제된 요청 수 일치; 빈 기간 0 |
| GET /admin/stats/latency | sample_count, missing_count, mean_ms, median_ms, p95_ms(선택), by_endpoint | NULL 분리, 표본 0이면 평균/중앙값 NULL, 서로 다른 표본 혼합 금지 |
| GET /admin/stats/errors | request_count, error_count(HTTP>=400), error_rate, by_status, 4xx_count, 5xx_count | 분모 0은 NULL; 4xx/5xx 구분 |
| POST /admin/logs/summary | summary_id, window, findings[{claim,source_ids}], model, prompt_version, status; evidence[{request_id,endpoint,status,elapsed_ms,started_at}] | 기간·필터 일치; bounded 집계/표본 및 실제 원본 근거. 없음은 insufficient_data, 실패/근거 불일치 표시 |
예시(합성): 요청 4건 중 서비스 실제 태그 3건(200/400/500), health 1건 제외. 3개 지연 100/200/300ms → mean 200ms, median 200ms, 오류 2/3=66.67%. 실제 검증 결과 아님. traffic/source 표기는 실제 실행/합성 구분.
## M5 요약 요청/응답
POST body {"from":"2027-01-04T00:00:00Z","to":"2027-01-05T00:00:00Z","traffic_kind":"service","source":"synthetic","endpoints":["/sessions/{session_id}/chat"]}. 실제 검색된 승인 개인정보 제외 요청 로그 ID만 근거로 허용, 목록·샘플 한도 및 대상 수 함께 반환. 임의 기간 확대 금지. JSON 출력 검증 실패 시 invalid_evidence; 빈 결과는 공급자 호출 없이 insufficient_data. 요청 별도 attempt purpose=ops_summary, 토큰/모델 기록하되 사용자용 AP 비교에는 포함하지 않는다.
## 연결·테스트
[DB](database-design_데이터베이스설계서.md) · [M5~7](log-summary-quality_로그요약품질검증.md) · [필수평가](course-milestones_필수평가과제추적.md). 실제 OpenAPI 스키마, 샘플 curl/Swagger 결과, 지속 적재/실패 및 권한 테스트는 1/4~5 증거로 남긴다.

### TECH-03 실시간 계약 (설계, 미구현)
- GET /admin/logs/live?cursor= : 승인된 운영자만, Redis Streams XREAD 커서·최근 이벤트·다음 커서·degraded 반환. 실제 API 요청 기록은 업무 통계와 분리. DB 저장 성공 후 XADD, Redis 실패 시 DB 조회. 실제 DTO·권한은 착수 전 합의.


### v2.12 S01 대화 상태 계약 보완 (기존 경로 유지)
- 세션/관찰은 /sessions, /observations, /events, /end의 기존 state·quality·warning_level을 이용하며 대화 처리와 독립한다. /chat의 기존 attempt_id·response_text/status·오류/상관 ID와 프런트의 실제 입력·STT 요청·재생 이벤트로 C0~C7을 도출한다. C0~C7 UI 상태 ID 때문에 신규 API 또는 DB 컬럼을 추가하지 않는다.
- C1/C5는 실제 녹음/재생 이벤트가 확인될 때만 표시; 재생 관측 불가 시 C4 응답 완료/재생 가능. 스피커/마이크 권한만으로 실행을 단정하지 않는다. C2/C3 실제 요청/응답·오류에 대응. 위험 이벤트 C6은 이전 세션·일반 대화의 늦은 응답/재생을 보류 또는 무시, 기본 경고 독립. 종료 후 지연 응답은 무효 처리. 실제 통합 검증은 예정된 QA 일정.
- [S01 상태 규약](03-wireframe_와이어프레임/wireframe_화면설계도.md).


### v2.12 데이터 관리 기준
기록은 임의 발급 세션 ID 기준. 얼굴·음성 원본, API 원본 본문·인증 헤더·키·IP 저장 금지. 개인정보 없는 검증 사례 사용, AI 응답 텍스트는 전화번호·이메일 패턴 마스킹 후 저장하며 개인정보가 확인되면 응답 텍스트를 제외하고 호출 정보만 기록. 완전한 익명화나 비식별화 구현을 뜻하지 않음.

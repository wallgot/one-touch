# API 설계서 v1.1 — FastAPI 설계 계약 (M0~M5, R14~R17)

> **v2.15 기준(2026-12-31)**: MVP 17건, 확정 기술스택·버전, 역할분담 1안, M0~M9, DEL01~04 및 1/4~5 개발·1/6 발표 일정 유지. PC 웹앱의 카메라 감지는 눈 개폐·눈 감김 지속시간만 대상으로 하며 대화·안전 안내 중에도 관찰을 유지함. 실제 설치·제품 동작 검증 및 공동환경 배포는 별도.

> **v2.5 (2026-12-30)** — DEL01 API 설계 문서 작성·완료: 저장소·통합 담당. 감지·팀장·프런트·QA 담당 검토, 팀장 최종 승인. 12/31 계약, 1/5 종료 전 실제 OpenAPI·호출 결과와 대조. [확정 책임 및 수용 기준](course-milestones_필수평가과제추적.md).

> **PL-14 (2026-12-29):** **MVP 총 17건 = 사용자 서비스 F번호 13건 + 운영·AI 품질관리 R14~R17 4건.** 모두 P0 필수 구현·QA. 원본 의견 46건(F01~F45+추가 의견 1건)은 역사적 모집단으로 그대로 유지하며, 6개 공통 요구사항과 M0~M9 필수 교육 평가 과제는 MVP 17건에 중복 합산하지 않는다. R14~R17 담당·협조 및 기존 일정의 변경은 없다.

> **TECH-03 (2026-12-29):** A안 기술 선정 승인. 전체 설치 DNS 실패, 실제 연동 미검증. 아래 과거 후보/기술 검토 표현은 선정 결정이 아닌 검증 과제로 읽으며, [TECH-03 기술스택 및 검증 기준](tech-stack_기술스택및검증기준.md)을 기술 결정 최신 기준으로 한다. 배포는 사용자 검증 결과 확인 후 별도 승인. MVP 17건·M0~M9·브랜드·역할·마감 불변.
2026-12-29 설계안. FastAPI/Streamlit/Supabase 확정, 경로·DTO/권한은 12/31 팀 합의, 구현·시험 1/4~5. 실제 /health 초기 연결 외 구현 완료 아님. 서비스 안전 경고는 LLM/DB/로그 실패와 독립.
## 공통 응답 및 오류
UTF-8 JSON, request_id 서버 UUID, UTC ISO8601, 숫자 ms·토큰은 정수/수치, NULL은 미제공/미측정(0과 구분). 요청 correlation은 서버 생성. 서버 발행 임의 발급 session/user ID(선택, 미인증이면 NULL); 승인된 운영자 토큰/로컬 접근 확인, 운영 조회와 사용자 경로 분리. 오류 형식 {"request_id":"uuid","error":{"code":"VALIDATION_ERROR","message":"개인정보를 포함하지 않는 설명"}}; 400 범위/잘못된 조건, 401 미인증, 403 권한, 404 미존재, 422 검증, 429 할당량, 502/503 공급자/DB 장애, 504 타임아웃. 실제 HTTP 상태로 기록; 사용자 안전 경고 우회 방지.
## 사용자·운영자 경로
| Method / Path | 입력 | 출력/책임 | 근거 |
| --- | --- | --- | --- |
| GET /health | 없음 | status/service; 테스트/health 별도 분류 | 기존 구현 |
| POST /sessions | 동의·source·client_request_id | session_id, state, started_at | F01/R01 |
| GET /sessions/{session_id}/state | 세션 ID | 세션·관찰·대화·경고 상태, revision, 응답 및 기록 상태 | F01/F11/F15/F17/F19 |
| POST /sessions/{session_id}/observations | event_id, observed_at, signal/quality,state,source | event_id, state; 원본 프레임 미전송 | F01/02/06/15 |
| POST /sessions/{session_id}/events | event_id, origin, state, observed_at, source | intervention_id, warning_level, fixed_message; camera 의심 시 즉시 기본 경고(LLM 비의존), user_report는 안전 안내 우선 | F08/09/11/13/16 |
| POST /sessions/{session_id}/chat | trigger, turn_id, audio_wav_base64?, event_id?, action?, AP/PV | 202 turn_id 접수, 상태 조회에서 완료/오류; 기본 경고와 별개 | F17/19/20/21 |
| POST /sessions/{session_id}/end | session_id | ended_at, state; 지연 응답 차단·장치 해제 | R07 |
| GET /admin/llm/calls | 기간·source·stage·purpose·model·AP/PV·trigger·status·cursor | 호출/응답·실제 모델·사용량(메타데이터), 로그 상세 | R14/R17 A02 |
| GET /admin/llm/usage | 기간·source·stage·purpose·model | input/output/total 관측 누계, 미제공 수, 표본 수 | R15/R17 A01 |
| GET /admin/llm/evaluations | 기간·source·purpose·AP/PV, case, experiment | 평가 종류·루브릭·점수·근거; 사용자 대화/운영 요약 분리 | R16/R17 A01/A02 |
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
POST body {"from":"2027-01-04T00:00:00Z","to":"2027-01-05T00:00:00Z","traffic_kind":"service","source":"synthetic","endpoints":["/sessions/{session_id}/chat"]}. 실제 검색된 승인 개인정보 제외 요청 로그 ID만 근거로 허용, 목록·샘플 한도 및 대상 수 함께 반환. 임의 기간 확대 금지. JSON 출력 검증 실패 시 invalid_evidence; 빈 결과는 공급자 호출 없이 insufficient_data(summary_id=null), 요약 행 생성 없음. 요청 별도 attempt purpose=ops_summary, 토큰/모델 기록하되 사용자용 AP 비교에는 포함하지 않는다.
## 연결·테스트
[DB](database-design_데이터베이스설계서.md) · [M5~7](log-summary-quality_로그요약품질검증.md) · [필수평가](course-milestones_필수평가과제추적.md). 실제 OpenAPI 스키마, 샘플 curl/Swagger 결과, 지속 적재/실패 및 권한 테스트는 1/4~5 증거로 남긴다.

### TECH-03 실시간 계약 (설계, 미구현)
- GET /admin/logs/live?cursor= : 승인된 운영자만, Redis Streams XREAD 커서·최근 이벤트·다음 커서·degraded 반환. 실제 API 요청 기록은 업무 통계와 분리. DB 저장 성공 후 XADD, Redis 실패 시 DB 조회. 실제 DTO·권한은 착수 전 합의.


## v2.15 사용자 세션 및 동시 실행 계약 (기준)
- 단일 PC 카메라 작업자와 단일 활성 세션. POST /sessions에 동의, source, client_request_id(UUID) 전달; 동일 ID 재호출은 동일 세션, 다른 활성 세션은 409. 카메라 실패 시 감지 불가 상태로 시작 가능하며 정상 판단으로 간주하지 않음. DB 장애와 로컬 기본 경고 분리.
- GET /sessions/{session_id}/state는 Streamlit 화면 갱신용 별도 비차단 조회. session_state(active/ended), observation_state(observing/drowsy/unavailable), observed_at, dialogue_state(C0~C7), warning_level, safety_latched, turn_id, revision, response_text(일시적), recording/playing(실제 이벤트), record_status 반환. 필요 시 저해상도 preview_jpeg_base64를 로컬 화면에만 반환하고 저장·외부 전송하지 않음. 1초 폴링 목표, 실제 확인 후 조정. 기본 서비스 집계에서 health로 분리. 관찰값이 2초 이상 갱신되지 않으면 unavailable(검증 시 조정). 상태 조회 실패 시 감지 상태 확인 불가 안내. 화면 종료/연결 단절 30초 후 세션 정리(검증 시 조정), 종료 요청은 즉시 장치 해제.
- POST /sessions/{session_id}/chat: 사용자 음성은 audio_wav_base64와 turn_id UUID, trigger=user, AP/PV. event 트리거는 서버 내부만. text는 고정 안내/평가용 내부 입력만 허용하고 사용자 문자 입력 대체 없음. 202로 turn_id 접수 후 별도 작업에서 STT→발화 분류→Gemini→TTS. GET state에서 진행 및 완료/오류 조회. 동시 대화 요청은 중복 turn_id 재응답 또는 409. 실제 STT, 생성, TTS 호출마다 별도의 attempt_id와 stage(stt/reply/ops_summary/tts). STT와 일반 답변에 purpose=driver, R16 비교는 reply만. 최근 완료 대화 3회까지 메모리에서 문맥으로 활용(원문 영속 저장 없음).
- 사용자의 명확한 졸음 호소는 STT 결과 확인 후 origin=user_report의 안전 이벤트로 기록, 카메라 상태와 별개. STT 실패/불명확할 때 음성 재질문, 반복 실패는 대화 보류. 카메라 징후는 origin=camera. source(real/synthetic)는 별도. 카메라 작업자는 관찰 및 기본 경고 처리 후 이벤트를 기록하며 HTTP/DB 완료를 기다리지 않음.
- 안전 이벤트는 현재 일반 응답/일반 음성 재생을 즉시 중단하고 turn 세대 번호를 증가시켜 늦은 응답 폐기. 단일 음성 출력 작업자가 camera 의심의 기본 경고음과 두 원인의 안전 안내를 일반 대화보다 우선 처리하고 동일 사건의 중복 경고 방지. AI/TTS 장애 시 로컬 사전 준비 경고음·고정 안내(재생 장치 정상일 때), 화면 상태는 실패와 구분. F15에 따라 재관찰하고 지속·재발 시 경고 단계 상승. 일반 대화는 자동 재생하지 않음. 안전 정차·휴식 후 사용자가 재개 선택(action=resume, 동일 chat 경로, 음성 불필요)하고 새로운 유효 관찰에서 지속 의심 없음이 확인된 때만 latch 해제; 감지 불가 시 재개 보류 또는 종료·재시작 안내. 주행 안전 판정이 아님.
- POST /end: 종료·세대 증가·대기 작업 결과 폐기·장치 해제. GET state 응답 revision과 session_id가 현재와 일치하는 때만 화면 갱신.
- 로그: session을 먼저 등록, API 요청 메타데이터(실제 202 등) 등록 후 종속 attempt/FK 등록. DB 장애 시 제한된 인메모리 큐, 동일 ID 재시도, 미적재 카운트. 음성/영상, API 원본 본문, 인증 정보는 영속 저장 금지. 운영 요약 OPS04 빈 데이터는 summary_id=null, insufficient_data, 공급자 호출·요약 행 생성 없음.

### v2.15 데이터 관리 기준
기록은 임의 발급 세션 ID 기준. 얼굴·음성 원본, STT 전문, API 원본 본문·인증 헤더·키·IP 저장 금지. 개인정보 없는 검증 사례 사용, AI 응답 텍스트는 전화번호·이메일 패턴 마스킹 후 저장하며 개인정보가 확인되면 응답 텍스트를 제외하고 호출 정보만 기록. 완전한 익명화나 비식별화 구현을 뜻하지 않음.

### 사용자 시나리오와 상태 전환 (v2.15)
1. S01/S02에서 장치 확인 후 세션 시작. 단일 카메라 작업이 눈을 관찰하며, 일반 대화·안전 안내·AI/DB 지연과 독립 실행. 감지 여부가 유효하지 않거나 새 관찰값이 없으면 unavailable 상태로 안내하고 복구 전까지 유지.
2. 일반 발화 → STT → Gemini 응답 및 TTS → 다음 발화 대기. 카메라 의심 없음은 계속 관찰. 단일 음성 출력에서 C1/C5는 실제 녹음·재생 때만 표시하며 C4는 음성 준비 상태임.
3. 유효 눈 감김 지속시간이 설정 기준에 해당하면 origin=camera의 drowsy 이벤트 → F08/09/11 기본 경고음·화면 경고 즉시 실행 → F16 안전한 정차·휴식 안내. 직접 호소 origin=user_report는 reported_drowsy로 기록하며 화면 및 안전 안내를 우선하되 카메라의 기본 경고를 따로 발생시키지 않음. 같은 안전 사건에서 두 경로가 겹치면 원인은 별도 기록하되 동일 기본 경고 중복 금지.
4. 안전 개입은 일반 음성·일반 대화를 즉시 보류하고 revision/turn_id로 뒤늦은 응답을 폐기. 안전 안내 중에도 관찰 지속; F15에서 의심 지속·재발 시 F13 재경고. AI/TTS 장애 시 사전 준비 고정 안전 음성(출력 가능할 때), 스피커 장애 시 화면 안내와 출력 실패 표시. 폴백은 실제 LLM/TTS 또는 재생 성공으로 집계하지 않음.
5. 안전 정차·휴식 후 사용자가 재개를 선택하고 **새로운 유효 관찰에서 지속 의심 없음**을 확인한 경우만 latch 해제. 감지 불가·의심 지속·재개 선택 없음은 보류. 이는 주행 안전 판정이 아님. S03 종료는 항상 가능하며 장치를 해제하고 세션과 지연 응답을 폐기.

### 데이터·운영 집계 기준 (v2.15)
- origin=camera: state=observing/drowsy/unavailable. events.signal은 유효 관찰의 눈 감김 지속시간(ms) 한 값만 기록; EAR은 내부 측정값. 감지 불가이면 signal=NULL. origin=user_report: state=reported_drowsy, quality/signal=NULL. 영상·음성 원본 및 STT 전문은 영속 저장하지 않음.
- source=real/synthetic(입력 맥락), traffic_kind=service/test/health/admin(HTTP 요청), origin(안전 사건 원인)을 서로 대체하지 않음. 합성 검증 입력이 실제 공급자 호출을 만들면 실제 attempt 및 공급자 반환 토큰을 기록하고 source=synthetic으로 분류.
- API 미들웨어는 모든 HTTP 요청의 안전한 메타데이터만 기록. HTTP 202는 요청 접수 상태이며 AI 성공/실패 또는 재생 성공이 아님. 실제 공급자 호출 시도별 attempt_id 및 stage(stt/reply/ops_summary/tts), purpose(driver/ops_summary/tts), 상태·요청/실제 모델·반환 usage를 저장; 실패/차단/재시도도 실제 호출이면 기록. request_id가 없는 서버 내부 안전 호출도 조회하며, 발생하지 않은 공급자 호출이나 고정 안내는 가짜 attempt를 만들지 않음.
- 토큰은 공급자 반환 input/output/total을 각각 기록하여 NULL과 실제 0을 구분; 누락 및 관측 건수 표시. 응답·요약 텍스트는 전화번호·이메일 패턴 마스킹, 확인된 개인정보가 있으면 텍스트 제외; STT 전문·원본 요청/응답 본문 저장 금지. 실제 합성·재생 결과 구분.
- A01 API 통계는 기간·경로·source·traffic_kind(기본 real/service); A01 AI 지표 및 A02는 기간·source·stage·purpose·model·AP/PV/status 등 해당 지표 필터만 적용. API 경로·traffic_kind로 request_id=NULL인 호출을 배제하지 않음. API 요청/AI 호출 수·실패 수와 토큰/품질을 분리하고 A01의 R16 AP 비교(2×2×2=8 reply 실제 호출 목표) 및 M6/M7 OPS01~03 개선 전후(6회 실제 호출 목표)도 분리함.
- 요약은 A01의 명시적 실행으로만 요청하고 정제 로그와 근거 ID를 대조; OPS04 빈 결과는 insufficient_data, 요약 행 및 공급자 호출 없음. Supabase가 원본이며 DB commit 후 Redis 알림; Redis 장애 시 DB 직접 조회. 저장 실패는 안전 처리와 분리하고 미적재 표시.

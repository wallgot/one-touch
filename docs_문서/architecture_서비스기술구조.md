# 서비스 기술 구조 — v2.14

> **v2.14 기준(2026-12-31)**: PC 실내·정차 환경의 음성 중심 웹앱. 카메라 관찰과 대화는 독립·병행하며 위험 안내 우선. MVP 17건·기술 및 버전·M0~M9·담당·1/4~5 개발 및 1/6 발표 유지. 실제 연동·제품 QA·공동환경 배포는 별도.

> **v2.4 (2026-12-30)**: 최신 [서비스 기획서](service-plan-final_최종서비스기획서.md) 기준. MVP 17건과 M0~M9, 기존 개발 담당 및 일정은 유지. v2.4 당시 기록이며 최신 구현 기준은 v2.14이다.

> **PL-14 (2026-12-29):** **MVP 총 17건 = 사용자 서비스 F번호 13건 + 운영·AI 품질관리 R14~R17 4건.** 모두 P0 필수 구현·QA. 원본 의견 46건(F01~F45+추가 의견 1건)은 역사적 모집단으로 그대로 유지하며, 6개 공통 요구사항과 M0~M9 필수 교육 평가 과제는 MVP 17건에 중복 합산하지 않는다. R14~R17 담당·협조 및 기존 일정의 변경은 없다.

> **TECH-03 (2026-12-29):** A안 기술 선정 승인. 전체 설치 DNS 실패, 실제 연동 미검증. 아래 과거 후보/기술 검토 표현은 선정 결정이 아닌 검증 과제로 읽으며, [TECH-03 기술스택 및 검증 기준](tech-stack_기술스택및검증기준.md)을 기술 결정 최신 기준으로 한다. 배포는 사용자 검증 결과 확인 후 별도 승인. MVP 17건·M0~M9·브랜드·역할·마감 불변.

> 2026-12-29 / 챗봇 형태·실제 생성형 LLM 활용·사용자 요청 없는 개입을 사용자 지정 방향으로 적용. Streamlit(프런트엔드)·FastAPI(백엔드)·Supabase(PostgreSQL DB) 필수 확정, 승인된 기술은 TECH-03 기준, 실제 연결·세부 구현은 검증 전.

[기획서](service-plan-draft_서비스기획서초안.md) · [요구사항](requirements_서비스요구사항.md) · [IA](03-wireframe_와이어프레임/ia_정보구조도.md) · [와이어프레임](03-wireframe_와이어프레임/wireframe_화면설계도.md) · [기능 선정 대조표](02-feature-planning_기능기획/feature-selection-draft_기능선정협의안.md).

## 1. 논리 아키텍처 (필수 스택 기준, 모듈 검토안)

```mermaid
flowchart LR
    W["웹캠 프레임(실내)"] --> V["행동·얼굴 신호 관찰"]
    V --> P["FastAPI: 위험 징후 이벤트/정책"]
    P --> A["F09 기본 경고음·F11 화면 알림 / LLM·TTS·저장 독립"]
    P --> C["이벤트 요약 · 현재 세션 맥락"]
    U["사용자 음성 입력(STT)"] --> UI["Streamlit: S01 상태·대화·음성 표시"]
    UI -->|202 비차단 음성 처리| C
    C --> L["실제 생성형 LLM"]
    L --> G["FastAPI: 응답 정책 검토·오류/지연 처리"]
    G --> H["응답 세대 확인·단일 음성 출력"]
    A --> H
    A --> UI
    H --> UI
    V --> STATE["세션 상태 GET /state"] --> UI
    P --> R["재관찰·재안내·중복 제한"]
    R --> V
    L --> LOG["R14 실제 호출·응답 로그 / R15 토큰 메타데이터"]
    G --> LOG
    LOG --> DB["Supabase PostgreSQL (확정) / 시도 ID·누락·중복 구분"]
    EVAL["R16 AP/PV별 동일 시나리오 평가"] --> DB
    DB --> API["FastAPI R17 읽기 조회·권한 제한"]
    API --> AD1["Streamlit A01 운영 대시보드"]
    API --> AD2["Streamlit A02 AI 응답 및 호출 이력"]
```

- LLM은 위험 징후 자체의 단독 판정이나 차량 제어를 하지 않는다. 즉시 안전 경고는 모델/API 호출을 기다리지 않고 독립적으로 작동한다.
- 사용자 메시지와 자동 감지 이벤트 두 경로에서 실제 생성형 LLM을 호출한다. 영상은 로컬 처리하고 음성은 STT에 필요한 범위에서만 전송하며 구조화된 감지 이벤트·최소한의 현재 세션 맥락을 사용한다.
- LLM의 지연·실패, 정책 위반 응답, 장치/감지 불가 상태, 세션 종료 후 늦은 응답을 구분한다. 사용자 대답이나 징후 미감지는 운전 안전 판정 아님.
- QA는 안전한 정차 또는 실내 모의 시연만 시행한다.

### 1.1 로컬 개발·통신 구조

- `frontend/`: Streamlit 서버, 사용자 UI·상태 표시·세션별 UI 상태. `backend/`: FastAPI 서버, 서비스 정책·API·LLM 호출과 필요 시 데이터 접근. 두 프로세스가 HTTP/JSON으로 통신하고 외부 API 키는 백엔드 환경에만 둔다.
- 감지 위치는 FastAPI의 OpenCV 로컬 전용 작업(한 프로세스만 웹캠 소유)을 채택한다. WebRTC는 미채택. 지속 관찰은 UI 재실행과 분리하며 원본 영상은 원칙적으로 시연 장치에서 처리, LLM에는 최소 이벤트만 제공한다.
- 현재 코드의 `GET /health`는 환경 연결 확인용이며 아래 제품 API 명세는 **검토 후보**: 세션 시작/종료, 상태 조회, 이벤트 등록, 사용자 대화. 세션/이벤트 ID와 응답 중복 방지·오류·타임아웃·장치 해제를 합의한다.
- `sql/`은 Supabase PostgreSQL SQL 관리용. 실제 테이블·DDL/권한 및 연결은 검증 전. `docs_문서/` 문서, `.vscode/` 실행 안내, `tests/` 확인 절차를 유지한다. [개발환경](development-setup_개발환경설치안내.md).

## 2. 모듈 설계 기록 (초안)

| 모듈 | 역할 | 데이터·인터페이스 후보 | 상태 |
|---|---|---|---|
| Capture/Detection | 웹캠 연결 및 관찰 신호 | 감지 가능/불가, 신호·위험 이벤트; 임계값 실험 후 | R01,R02 MVP 확정 / 구현 방식 검토 |
| Intervention Policy | 이벤트 분류, 기본 안전 경고, 중복·재안내 | 이벤트 ID/종류/시각/상태, 경고 여부 | R03,R05,R06 MVP 확정 / 구현 방식 검토 |
| Chat Session / LLM | 사용자/이벤트 대화 문맥과 생성 응답 | 입력 종류, 필요한 세션 메시지, 이벤트 요약, 생성 성공/오류 | R04,R05 생성형 LLM 필수 방향, 공급자 미정 |
| UI/Voice | 메시지 구분·웹캠 상태·TTS, STT MVP 확정 | 시스템 경고 / 생성 응답 / 오류 / 입력·출력 상태 | R01~R06,R08 MVP 확정; R07 세션 기본 보완 |
| Session/Data | 시작·종료·장치 해제·최소 이벤트 | 세션 ID·상태, 일반 사용자 기록은 미정, R14~R16 로그 영속 저장 필수 | R07,R10,R14~R16 |
| LLM Observability | 호출·응답·토큰·AP/PV 평가 이력 | 실제 metadata, 시도 ID, 개인정보 마스킹 후 응답 및 누계 | R14~R16 추가 필수 |
| Admin | 로컬 제한 누계 및 호출 상세 | FastAPI 읽기 조회, Streamlit A01 운영 대시보드 / A02 AI 응답 및 호출 이력 | R17 추가 필수, R11/A03 정책 기획 |

## 3. 기술 결정 기록 (검증 후)

| 검토 항목 | 확인할 내용 | 상태 |
|---|---|---|
| 프런트엔드 | Streamlit | **필수 확정** |
| 백엔드 | FastAPI | **필수 확정** |
| 연속 웹캠 | OpenCV 로컬 전용 작업; WebRTC 미채택, 사진 캡처만으로 대체하지 않음 | 선정 승인 / 실검증 전 |
| 감지 모델·규칙 | OpenCV 입력 + MediaPipe Face Landmarker 채택; 모의 징후/감지 불가·임계값/오탐 검증 | 선정 승인 / 실검증 전 |
| 생성형 LLM | Gemini 3.5 Flash-Lite 선정 승인; 공식 모델 ID gemini-3.5-flash-lite 확인(E20), 실제 팀 계정 모델 조회/호출, 사용자/이벤트 두 경로, 맥락 활용, 응답 정책·지연·비용·키 보호 | 선정 승인 / 실검증 전 |
| 음성 | st.audio_input WAV → Gemini 전사/응답; TTS 별도 model gemini-3.8-flash-lite-tts (v1beta); winsound 독립 경고 | 선정 승인 / 실검증 전 |
| 데이터 | 영속 LLM 로그 필수, Supabase(PostgreSQL) 확정; FastAPI만 접근, 연결/스키마·RLS/grant·삭제/개인정보 보호 | DBMS 확정 / 실제 구현·검증 전 |
| 환경·역할 | 4인 공통 환경 배포·설치·연동 인수, 저장소·통합 전담 및 4인 역할 확정 | 인수·권한 검증 전 |

12/30(수) 기획서 제출 후 확정 역할 및 전담자 업무를 인계하고 12/31 재검증·승인 후 공통 환경 배포·설치 및 사전 기술/API 스모크 테스트, QA 준비를 진행한다. 제품 기능 구현은 하지 않는다. 1/4~5 실제 구현·QA·결함 수정·전체 문서 및 발표자료 완성, 1/6은 발표 전용. 나머지 세부 기술·수용 기준은 검증 후 결정. [WBS](wbs_상세업무일정표.md) · [QA 계획](07-qa_품질검증/README_QA검증안내.md).

## 4. 추가 R14~R17 구현 설계

12/29 [기획 보완 조사 종합보고서 E01~E32](01-user-research_사용자리서치/planning-research-report_기획보완조사종합보고서.md) §4~5 참조. E13/E14: Streamlit 사진 위젯/프래그먼트와 연속 취득 분리, E15/E16: 로컬 카메라 한 소유자 후보 및 타임스탬프 기반 처리, E18/E19/E31/E32: 버튼 녹음과 별도 STT/TTS·자동재생 제한, E20/E21/E30: 모델 ID 및 실제 사용량 스키마, E24: SQLite 트랜잭션·동시 쓰기 당시 비교 근거(미채택). TECH-02/SDB01~04: Supabase 확정. 보고서의 ERD는 논리 모델 후보(SESSION/EVENT/INTERVENTION/LLM_ATTEMPT/PROMPT_VARIANT/EVALUATION)이며 테이블/DDL·제품 API 확정 아님. R14~R17 영속 기록·조회와 M0~M9 평가층을 함께 적용. 12/31 환경 인수·스모크에서 실제 수용 기준 및 검증 결과 확인.

LLM 어댑터 → 호출 시도 ID·상태·실제 모델·usageMetadata·개인정보 마스킹 후 응답 → 영속 로그 → 사용량 집계 및 평가 → FastAPI 읽기 API → Streamlit A01 운영 대시보드 / A02 AI 응답 및 호출 이력. 실패·재시도·누락·대체 구분 및 중복 제거. 안전 경고는 독립 경로이며 DB·LLM 실패에도 즉시 출력. R10 확장·전체 관리자 시스템 미확정. [운영·AI MVP 명세](llm-observability_프롬프트응답및사용량관리.md) (필드·API 후보·QA). 실제 DB/코드 미작성.


A03 운영 및 데이터 관리 정책은 문서 기획만, R10 일반 사용자 세션 이력 및 종합 운전자 관제는 미구현/확장 범위. F09 기본 경고음·F11 시각 알림은 F20 TTS와 LLM·로그 저장 실패에 독립적이다. 위 구조는 논리 설계이며 Supabase 외 후보 선택 및 실제 Supabase 연결/실행은 미검증이다.

**DB 구현 경계:** Streamlit → FastAPI(접근 확인·조회·저장) → Supabase PostgreSQL. UI/감지 모듈에서 DB 직접 접근 금지. 서비스 키가 RLS를 우회하는 경우 서버 자체 권한 검증 필수. [공동 DB 계약/준비](supabase-setup_Supabase공동DB준비.md) · [감지 모델 검토](motion-detection-review_동작감지모델검토.md).


## M0~M9 운영 처리 구조
```mermaid
flowchart LR
 U["Streamlit S01"] --> M["FastAPI 공통 미들웨어"]
 A["Streamlit A01/A02"] --> M
 M --> P["세션/감지/경고/사용자 LLM"]
 P --> G["Gemini 사용자용"]
 M --> D["Supabase api_requests"]
 P --> L["Supabase llm_attempts"]
 D --> Q["정제·3종 통계"]
 Q --> A
 D --> H["운영 로그 요약"]
 H --> GG["Gemini 운영용"]
 H --> L
 H --> A
 H --> E["정답 평가·전후 실험"]
 E --> A
 L --> A
 Q -. "검토" .-> R["Redis Streams (선정 승인, 미검증)"]
```
[API](api-design_API설계서.md), [DB](database-design_데이터베이스설계서.md), [운영 요약](log-summary-quality_로그요약품질검증.md). M1 API 로그 vs R14 호출 로그: 분모·ID 분리. 사용자 경고 독립. uv/pandas/Redis Streams 선정 승인, 실제 검증 및 배포 승인 전.


## v2.14 — 상세 기술 아키텍처(7-3)
![로컬 PC, FastAPI, 외부 서비스 상세 아키텍처](03-wireframe_와이어프레임/assets_v2.14/architecture.png)

- 로컬 작업자: 웹캠 → OpenCV → MediaPipe Face Landmarker → 눈 관찰값/품질/시간 → 상태 판단. 원본 영상은 메모리로만 처리. 기본 경고(winsound)와 고정 안전 행동 권고는 LLM·DB에 의존하지 않는다.
- Streamlit S01~S03: 세션 시작/종료, 감지/경고 상태, 정차 시 버튼식 음성 입력. A01/A02: 운영 통계·요약·AI 호출 상세. REST JSON으로 FastAPI 연동.
- FastAPI: /sessions, /observations, /events, /chat, /end, GET /sessions/{session_id}/state; /admin/stats/{usage,latency,errors}, /admin/logs/{summary,live}, /admin/llm/{calls,usage,evaluations}. 구체 경로/요청/응답은 API 설계서가 기준.
- AI 오케스트레이터: Gemini 3.5 Flash-Lite(텍스트/WAV) 및 지정 3.8 Flash-Lite TTS. driver/ops_summary/tts 구분, 실제 모델·개인정보 마스킹 후 응답·토큰·오류·지연 수집. 실패 시 사용자 기본 안전 경고 유지.
- Supabase PostgreSQL: 세션, 감지 이벤트, API 로그, AI 호출/사용량, 요약/근거, 품질 비교(3NF 논리·물리 ERD 및 권한). 정제 및 SQL/pandas 기반 통계의 원본.
- Redis Cloud Streams: DB 적재 후 화면 갱신 이벤트; 실패 시 DB 조회·저하 표기. 인증키 서버 측, 원본 영상 미적재. 외부 배포는 범위 제외.


### v2.14 데이터 관리 기준
기록은 임의 발급 세션 ID 기준. 얼굴·음성 원본, API 원본 본문·인증 헤더·키·IP 저장 금지. 개인정보 없는 검증 사례 사용, AI 응답 텍스트는 전화번호·이메일 패턴 마스킹 후 저장하며 개인정보가 확인되면 응답 텍스트를 제외하고 호출 정보만 기록. 완전한 익명화나 비식별화 구현을 뜻하지 않음.

## v2.14 구현 기준
- 카메라 관찰과 음성 대화는 세션 시작 후 병행. 카메라 작업자는 FastAPI 로컬 단일 소유자, 화면은 별도 GET /sessions/{session_id}/state로 상태를 갱신. 음성 요청은 202 접수 후 독립 처리하여 UI 대기 중에도 카메라 관찰 지속.
- S01의 관찰 상태, 대화 C0~C7, 경고 상태는 독립적으로 표시. 기본 경고음·안전 안내가 일반 답변보다 우선; 위험 발생 시 일반 재생을 중단하고 늦게 도착한 답변은 폐기. 경고 이후 징후 지속/재발은 F15 재개입. 안전 정차·휴식 후 사용자 재개 선택 및 감지 상태 확인; 자동 일반 대화 복귀 없음.
- 음성 입력은 최초 시작 버튼 이후 버튼식 녹음(MVP). STT에 실패하면 짧은 음성 재질문, 반복 실패 시 보류. 문자 입력 대체 없음. 사용자 직접 졸음 호소는 카메라 판단과 별개로 안전 안내. F18 예약어 호출, 주행 중 최소 상태 표시, 모바일 백그라운드·앱 전환 복귀는 후속 개발.
- 경고음과 안전 안내는 AI/DB 실패와 분리, 단일 음성 출력 담당에서 순서를 보장. 상태 조회 중단·장치 오류는 감지 불가 안내; 종료 시 장치 해제, 이전 세션 응답 폐기. 실제 QA는 1/4~5.
- Supabase 원본 적재 성공 후 Redis Streams 갱신. Redis 장애 시 DB 재조회. API 요청·실제 AI 호출·카메라/호소 이벤트의 ID와 분모를 분리.

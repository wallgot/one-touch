# Supabase 공통 DB 준비·배포 및 인수 절차

> **PL-14 (2026-12-29):** **MVP 총 17건 = 사용자 서비스 F번호 13건 + 운영·AI 품질관리 R14~R17 4건.** 모두 P0 필수 구현·QA. 원본 의견 46건(F01~F45+추가 의견 1건)은 역사적 모집단으로 그대로 유지하며, 6개 공통 요구사항과 M0~M9 필수 교육 평가 과제는 MVP 17건에 중복 합산하지 않는다. R14~R17 담당·협조 및 기존 일정의 변경은 없다.

> **TECH-03 (2026-12-29):** A안 기술 선정 승인. 전체 설치 DNS 실패, 실제 연동 미검증. 아래 과거 후보/기술 검토 표현은 선정 결정이 아닌 검증 과제로 읽으며, [TECH-03 기술스택 및 검증 기준](tech-stack_기술스택및검증기준.md)을 기술 결정 최신 기준으로 한다. 배포는 사용자 검증 결과 확인 후 별도 승인. MVP 17건·M0~M9·브랜드·역할·마감 불변.

> 2026-12-29 TECH-02 / **확정: Supabase(PostgreSQL)**. 수업에서 사용한 도구를 활용하는 사용자 결정. SQLite 미채택. Streamlit/FastAPI 및 MVP 17건(F 13 + R14~R17 4), 역할과 50개 WBS 및 개발 일정 불변. 프로젝트 생성·계정 초대·키 발급·스키마·연동·실제 DB 검증은 아직 하지 않았다.

## 1. 서비스 경계와 준비 책임

```mermaid
flowchart LR
    U["Streamlit S01 / A01 / A02"] -->|"승인된 HTTP/JSON"| B["FastAPI: 정책, 저장/조회, 접근검사"]
    D["감지 모듈: 비식별 이벤트"] --> B
    L["LLM 어댑터: 응답/사용량"] --> B
    B -->|"승인된 서버 접속"| S["Supabase PostgreSQL: 팀 합성 데이터"]
    B --> W["독립 기본 안전 경고"]
```

- 수업 DB와 분리된 팀 전용 개발 프로젝트 1개를 **권장**. 프로젝트 소유자, 요금·지역·한도, 접근 범위는 팀장/전담자 확인 후 확정한다. 기존 수업 프로젝트 재사용/변경, 신규 유료 리소스 구매 금지.
- 저장소·통합 담당이 Supabase 준비, 스키마/SQL 버전, 백엔드 접속, R14/R15 저장/집계와 R17 API 주책임. 프런트·QA는 FastAPI 읽기 API와 실제 DB의 합성 값 대조, 팀장은 LLM 메타데이터 인계, 감지 담당은 합성 이벤트 인계. 역할 변경 없음.
- Streamlit이나 감지 모듈이 DB에 직접 연결하지 않는다. 안전한 정차/실내 PC 로컬 시연; DB가 클라우드라는 점이 외부 웹 서비스 배포 승인이나 사용자 데이터 외부 수집을 뜻하지 않는다.
- Supabase Auth·Storage·Realtime 등 추가 제품 기능은 확정 범위 아님. R17 관리 화면 A01/A02 읽기만, A03 정책 문서만. 콘솔 관리 권한과 앱 운영 대시보드 권한은 다르다.

## 2. 12/31 공동환경 준비 순서 (제품 구현은 1/4~5)

| 단계 | 누가 / 실행 | 완료 증거 |
|---|---|---|
| 1. 소유자·프로젝트 | 팀장+전담자: Dashboard에서 팀 개발 프로젝트 신설 및 분리 확인; 비밀번호/요금/지역 확인, 전원 개별 계정 | 프로젝트 식별명(비밀값 제외), 소유/관리/조회 책임, 비용 한도 |
| 2. 접근·권한 | 전담자: 필요한 사람만 최소 권한, 개발/시연 접근 경로 합의. 공개 데이터 조회/쓰기 차단, RLS와 grant 확인 | 권한표 및 익명 조회/쓰기 차단 시험 계획; 실제 설정 증거 |
| 3. 기준환경 | 전담자: 깨끗한 Windows/Python 3.12 후보 venv에서 기존 requirements와 supabase SDK 후보 호환성 검증, pip check, 버전 고정 후보; 실패 시 직접 PostgreSQL 드라이버 등 동일 Supabase 대안 검토 | 정확한 버전 목록, 기존 두 서버+단위검사; 승인된 환경 변경 PR |
| 4. 데이터 계약 | 전원: 최소 필드, 접근·RLS/grant, 합성 TEST_RUN_ID(전용 synthetic session_id), ID·NULL/0, 삭제 기준, SQL 적용 순서 합의 | 스키마/계약 버전, 합성 입력·예상 결과, 승인 |
| 5. DB 스모크 | 전담자와 프런트·QA: 승인 후 별도 개발 프로젝트의 고립된 합성 전용 시험 테이블에 삽입·조회·거부·정리 시험. 제품 테이블/모듈 구현은 1/4 이후 | 합성 결과 ID·날짜·PASS/FAIL/미실행(키/원본 제외) |
| 6. 4인 인수 | 전원: 동일 SHA/환경, 두 로컬 서버 및 장치 확인, 승인된 공동 DB 연동 경로 확인. 비인가자는 전담자 백엔드 실행/승인된 모의 계약 및 통합 세션으로 검증 | 4/4 인수표, 실제 Supabase/모의 구분, 미통과 BLOCKED |
| 7. 착수 조건 | 12/31 종료 전 전담자+팀장: 버전/계약/권한/시험 확인, 장애 해결·보류 명시. 1/4 본개발 전 확인 | D.2/D.3/D.10~12 체크리스트; 실패 시 임의 SQLite 전환 금지 |

## 3. 로컬 백엔드 환경 (변수명·SDK 권고안)

SDK 후보 검증: 전담자가 별도 깨끗한 가상환경에서만 `python -m pip install supabase` → `python -m pip check` → `python -m pip freeze` 및 기존 연결 테스트를 준비한다. 기존 requirements에 아직 추가하지 않았다. 승인 후 잠금 목록 확정. Data API(SDK) vs PostgreSQL 직접 연결은 12/31 결정.

| 항목 | 예시 / 관리 |
|---|---|
| `SUPABASE_URL` | 승인된 팀 개발 프로젝트 URL 확인, 백엔드 환경 설정 |
| `SUPABASE_SECRET_KEY` | 서버 인증 예시. secret/service_role은 RLS를 우회하므로 전담자 통제 백엔드만, 관리자 키 일괄 전파 금지 |
| `SUPABASE_PUBLISHABLE_KEY` | 최소 권한/사용자 인증 방식 선택 시 후보. 공개 가능 여부와 실제 조회·쓰기 권한은 다름. RLS·grant·JWT 검토 |
| `DATABASE_URL` | 직접 PostgreSQL 드라이버 승인 시 대체 후보. SSL·pooler·최소 권한 연결 검토, 비밀번호 포함 문자열 비공개 |
| `TEST_RUN_ID` | 합성 데이터 실행/팀원 구분용 논리 변수 후보 |
| `API_BASE_URL` | 기존 Streamlit→FastAPI 로컬 주소 기본 http://127.0.0.1:8000 |

설정 예시(값 없는 안내; .env 자동 읽기나 DB 헬스 API는 아직 구현되지 않음):

```text
SUPABASE_URL=
SUPABASE_SECRET_KEY=
TEST_RUN_ID=
```

비밀값은 승인된 백엔드 프로세스 환경 또는 팀 비밀관리 경로에 직접 저장. 카톡, GitHub, AI 대화, .env.example, 화면 캡처, 명령 기록에 키/DB 비밀번호를 남기지 않는다. git status/diff --cached, ignore 규칙·실제 로그 확인. 누출 시 담당자 통보 및 키 회전.

전원에게 elevated key를 배포할 필요는 없다. 각 사람은 로컬 FastAPI/UI 및 모의 계약을 재현한 뒤 전담자 통제 백엔드로 같은 합성 데이터 조회/통합 시험에 참여한다. 개인 로컬 백엔드로 실제 DB를 연결하는 인원은 팀장 승인과 별도 최소 권한/서버 키 보관 조건을 만족해야 한다. 원격 endpoint가 필요한 경우 별도 인증·TLS/접근 통제를 검토하며 인터넷 공개를 기본으로 하지 않는다.

## 4. 논리 스키마·DDL 경계

아래는 기존 논리 모델의 Supabase 적용 후보. 명칭·필드·API 경로는 12/31 합의, 실제 제품 DDL/코드는 1/4~5. 모든 관찰 프레임을 DB에 저장하지 않는다.

| 논리 엔터티 | 필수 연결 및 데이터 |
|---|---|
| SESSION / OBSERVATION_EVENT / INTERVENTION | 비식별 session/event ID; 시각·observable·상태·source(real/synthetic)와 origin(camera/user_report)·경고 연결. R10 일반 사용자 이력 확장 금지 |
| LLM_ATTEMPT | attempt_id unique, session/event ID(해당 시), trigger·source·AP/PV·SC/run, 요청/실제 모델, 비식별 응답, status·latency, 사용량(미제공 NULL vs 실제 0) |
| PROMPT_VARIANT / EVALUATION | AP/PV 버전·시나리오·회차·실제 응답 ID, 평가 척도/근거·안전 결과 |
| 조회 계약 A01/A02 | 관측 누계 및 미제공 건수, 호출 id·모델/AP/PV·기간 필터, 상세·빈 상태·접근거부 |

PostgreSQL 제약 후보: attempt_id unique/PK, 외래키 및 nullable 사용량, 비음수 사용량, UTC timestamptz; 재시도는 새 ID, 동일 ID 재등록 멱등 처리. 실제 usage total을 누계하고 미제공을 0으로 바꾸지 않는다. TEST_RUN_ID(전용 synthetic session_id)로 합성 데이터 분리. 원본 얼굴/음성·영상·실명·번호·키·DB 백업 저장/공개 금지. 보존·삭제 기간은 승인 필요.

sql/에서 승인된 순번/날짜 SQL과 변경 이력, 비식별 샘플만 버전 관리. 전담자만 승인된 변경을 팀 개발 프로젝트에 적용하고 적용 버전/시험 기록을 남긴다. 기존 수업/운영 DB 변경, reset/전체 삭제, 개인 임의 DDL 금지. CLI 사용 시 공식 migration 경로 별도 합의.

## 5. 합격 조건 (기존 QA/WBS)

| 점검 | 기대 결과 |
|---|---|
| 접속·인증 | 승인된 경로만 접속. 잘못된 URL/인증·네트워크 오류 시 명확한 실패, 키 출력 없음 |
| 삽입/조회/재시작 | 합성 고유 시도 1건 등록 → 동일 행 읽기 → FastAPI 재시작 뒤 동일 값 확인 |
| 중복·동시성 | 동일 attempt_id 재등록은 누계 불변; 다른 두 ID 동시 삽입 후 두 건 확인 |
| 토큰·평가 | 실제 0·미제공 NULL, AP/PV/SC·출처 분리, 모의/실제 혼동 없음 |
| 권한 및 조회 | RLS/grant·익명 읽기/쓰기 차단. FastAPI 접근 체크 실패는 거부, 비밀키의 RLS 우회에 의존하지 않음 |
| DB 실패 | 저장 장애 별도 상태, 독립 F09/F11 기본 경고 작동, 거짓 누계/저장 성공 금지 |
| 정리 | 시험 TEST_RUN_ID(전용 synthetic session_id) 범위만 확인 후 삭제, 다른 팀 데이터 유지, 담당·시각 기록 |

실제 SDK 및 연결 미확인, 팀 인수 0/4. 기술 선택 확정과 제품 구현/QA는 구분한다.

## 6. 근거 ID와 출처 (조회 2026-12-29)

| ID | 공식 출처 | 확인한 가능성 및 제한 |
|---|---|---|
| SDB01 | [Supabase Python 초기화](https://supabase.com/docs/reference/python/initializing) | Python 초기화 방식, 실제 설치/접속 미검증 |
| SDB02 | [API keys](https://supabase.com/docs/guides/getting-started/api-keys) | publishable/secret 구분, secret/service_role RLS 우회 |
| SDB03 | [Row Level Security](https://supabase.com/docs/guides/database/postgres/row-level-security) | 행 접근 제어, grant·정책·FastAPI 권한 시험 필요 |
| SDB04 | [Database migrations](https://supabase.com/docs/guides/deployment/database-migrations) | SQL 변경 이력/버전 관리 개념, CLI 및 실제 migration 미채택·미실행 |


## 교육 필수 M1~M4 공동설계 준비
[API]( api-design_API설계서.md) · [DB](database-design_데이터베이스설계서.md). 12/31 팀 개발 DB의 ERD/DDL 후보·최소 접근, 합성 로그/정제/집계 계약 확인. uv/pandas/Redis는 가이드 제시, 정확한 버전·방식 검토; 코드/requirements/DDL은 본 단계 변경하지 않는다. 실제 제품 구현 1/4~5.

## v2.14 데이터 적재 계약
[DB 설계서](database-design_데이터베이스설계서.md) v1.1 기준. 카메라/직접 호소 origin 분리, stage별 실제 AI 호출, 세션·요청 부모 행 우선 등록, 실패 큐와 미적재 표시. TEST_RUN_ID는 전용 synthetic session_id로 매핑. 운영 기본 필터 service+real. 환경 배포/실제 DDL·RLS/권한 검증은 별도.

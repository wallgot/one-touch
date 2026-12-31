# 공통 개발환경 설치·실행·배포 안내 (Development Setup)

> **PL-14 (2026-12-29):** **MVP 총 17건 = 사용자 서비스 F번호 13건 + 운영·AI 품질관리 R14~R17 4건.** 모두 P0 필수 구현·QA. 원본 의견 46건(F01~F45+추가 의견 1건)은 역사적 모집단으로 그대로 유지하며, 6개 공통 요구사항과 M0~M9 필수 교육 평가 과제는 MVP 17건에 중복 합산하지 않는다. R14~R17 담당·협조 및 기존 일정의 변경은 없다.

> **TECH-03 (2026-12-29):** A안 기술 선정 승인. 전체 설치 DNS 실패, 실제 연동 미검증. 아래 과거 후보/기술 검토 표현은 선정 결정이 아닌 검증 과제로 읽으며, [TECH-03 기술스택 및 검증 기준](tech-stack_기술스택및검증기준.md)을 기술 결정 최신 기준으로 한다. 배포는 사용자 검증 결과 확인 후 별도 승인. MVP 17건·M0~M9·브랜드·역할·마감 불변.

> 12/30(수) 기획서 제출·확정 역할/전담자 업무 인계 이후 12/31 검증 승인 후 공통환경 배포 및 4인 인수. 기존 초기 뼈대는 develop에 반영되어 있지만 실제 배포·4인 설치 완료가 아니다. 제품 기능 구현은 1/4~5에만 진행한다.

> 2026-12-29 / 초기 연결 확인용 기준선 검토. **Streamlit(프런트엔드), FastAPI(백엔드), Supabase(PostgreSQL DB) 필수 기술 확정**. MVP 17건(F 13 + R 4) 및 역할은 확정되었다. 감지·LLM·음성·Supabase 연결/스키마·배포 기술, Python 및 의존성 버전은 검토 중이다. 최초 뼈대는 API 연결 확인만 구현하며 제품 기능 완료가 아니다.

## 1. 로컬 구조 (영문/한글 병기)

```text
one-touch/
├─ .git/            (Git 이력: clone 하면 자동 생성)
├─ .github/         (PR 양식·브랜치 검사)
├─ .vscode/         (공통 실행 설정: 개인 설정은 공유 제외)
├─ backend/         (백엔드 FastAPI: main.py)
├─ frontend/        (프런트엔드 Streamlit: app.py, api_client.py)
├─ sql/             (Supabase PostgreSQL 스키마/마이그레이션 자료)
├─ docs_문서/       (기획·설계·일정·회의·설치 안내)
├─ tests/           (연결 확인·검증)
├─ requirements.txt (설치할 필수 패키지 초기 목록)
├─ .gitignore       (공개 커밋 제외)
└─ README.md        (처음 읽을 안내)
```

기존 src/ 자리 표시자를 새 구조로 옮겼으며 문서 전용 경로는 영어_한글 병기로 개편했다. 코드 및 실행·설정 경로는 동일하다. GitHub에서는 같은 저장소를 팀원별로 clone하며 기존 사용자의 실제 작업 파일을 삭제하거나 다른 폴더로 덮어쓰지 않는다. .git/, .venv/, 실제 키·개인 설정을 ZIP으로 복사 배포하지 않는다. 확정된 저장소·통합 담당이 전담하며 [전담자 운영](repository-management_저장소전담자운영.md) 기준을 따른다.

## 2. 최초 받기 (Windows PowerShell, 명령 예시)

전담자가 공지한 브랜치/기준 커밋을 사용한다. 초기 PR 검토 중에는 전담자가 합의된 PR 브랜치를 임시 검증 대상으로 지정할 수 있다. [공동개발 착수 계획](development-kickoff_공동개발착수계획.md)의 G0~G4·인수표와 [공동개발 마스터프롬프트](development-master-prompt_공동개발마스터프롬프트.md)를 확인한다. **팀 기능 개발은 리뷰된 develop 기준선에서만 시작**한다. 작업 브랜치명은 [Git 브랜치 운영 가이드](git-workflow_Git협업안내.md#브랜치-이름-규칙)의 `접두어/작업-내용` 형식 및 허용 5개 접두어를 따른다. 승인 전 임의 생성하지 않는다. 기존 clone은 git status로 변경사항을 확인한 후 git fetch origin, git switch develop, git pull --ff-only origin develop 수행한다. 로컬에 develop이 없다면 git switch -c develop --track origin/develop 사용. 변경사항이 있다면 전담자와 확인 후 진행한다.

```powershell
git clone https://github.com/wallgot/one-touch.git
cd one-touch
git switch develop
git rev-parse --short HEAD
python --version
```

- VS Code에서 **프로젝트 루트 폴더** 열기. Git, Python, VS Code 설치 여부 확인.
- Python 버전은 Streamlit·FastAPI와 후보 영상 패키지 호환성 검증 후 전담자가 동일 기준을 공지한다. python / py 명령이 실패하면 설치된 Python 실행 파일 경로를 확인한다. 실행 가능한 버전을 사용하되 환경 통일 전에는 본개발 기준선으로 확정하지 않는다.

## 3. 공통 가상환경과 설치

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m pip check
.\.venv\Scripts\python.exe -m pip freeze
```

터미널 활성화가 없어도 위 명령으로 같은 가상환경 Python을 사용한다. requirements.txt는 최소 연결 확인 목록으로 정확한 버전 잠금은 아직 이루어지지 않았다. 전담자는 호환성과 설치를 확인한 실제 기준 환경의 Python·패키지 버전을 기록하고 별도 변경 PR로 재현 가능한 설치 목록(잠금/고정 버전)을 관리한다. 패키지를 임의 설치 후 전원 기준으로 공지하지 않는다.

## 4. 두 서버 실행

각기 다른 터미널 두 개에서 프로젝트 루트를 유지한다.

| 터미널 | 실행 명령 | 주소/정상 확인 |
|---|---|---|
| 1 백엔드 | `.\.venv\Scripts\python.exe -m uvicorn backend.main:app --host 127.0.0.1 --port 8000` | [Swagger API 문서](http://127.0.0.1:8000/docs), [health](http://127.0.0.1:8000/health) |
| 2 프런트엔드 | `.\.venv\Scripts\python.exe -m streamlit run frontend/app.py --server.address 127.0.0.1 --server.port 8501` | [Streamlit 초기 화면](http://127.0.0.1:8501) |

VS Code: Terminal → Run Task → “백엔드 실행 (FastAPI)” 및 “프런트엔드 실행 (Streamlit)”을 각각 실행할 수도 있다. Windows 가상환경 경로를 전제로 한다. 서비스 외부 공개 배포가 아닌 각자의 로컬 PC 실행이다.

```mermaid
flowchart LR
  U["브라우저 (8501)"] --> F["Streamlit 화면"]
  F -->|GET /health| B["FastAPI (8000)"]
  B -->|JSON 응답| F
  F --> U
```

- GET /health: `{"status":"ok","service":"one-touch-backend","scope":"environment-check"}`를 반환한다.
- 초기 화면의 “백엔드 연결 확인” 버튼을 눌러 성공 메시지를 확인한다. 터미널 1에서 Ctrl+C로 종료한 후 버튼을 다시 눌러 실패 안내를 확인하고 백엔드를 다시 시작한다.
- 별도 터미널 3에서 `.\.venv\Scripts\python.exe tests/smoke_http.py`를 실행한다. 이는 /health 및 Streamlit HTTP 진입과 연결 클라이언트를 검사하고, UI 버튼의 실제 반영은 수동 확인한다.
- `.\.venv\Scripts\python.exe -m unittest discover -s tests -p "test_*.py"`로 HTTP 클라이언트 단위 검사를 실행한다.
- 기본 API 주소는 로컬 8000. 변경이 필요할 경우 프런트엔드 실행 전 PowerShell에서 `$env:API_BASE_URL = "http://127.0.0.1:8000"` 등으로 설정한다. 테스트는 기본 프런트 포트 8501 기준이다. 실제 API 키는 환경에만 설정하고 공유/출력하지 않는다.
- 종료 시 터미널 1·2 각각 Ctrl+C. 포트 충돌·Python/패키지 버전 불일치 시 전담자에게 오류 메시지(비밀값 제외)를 공유한다.

## 5. 준비 단계 검증 기록

| 테스트 | 결과 (2026-12-29) |
|---|---|
| Python 코드 컴파일 | develop 주요 초기 파일과 일치 대조 후 로컬 번들 Python 3.12.16 코드 7개 컴파일 통과(12/29) |
| HTTP 클라이언트 단위검사 | CI 및 12/29 로컬 재실행 3/3 통과(성공·타임아웃·예상과 다른 응답) |
| 로컬 설치 | 이전 Python 3.15.2 환경의 Streamlit 설치 실패(원인 미확인); 이번 번들 Python 3.12.16에는 Streamlit/FastAPI/uvicorn 미설치, 설치·두 서버 재실행은 12/31 |
| 두 서버 실제 실행·UI | 로컬 미검증 |
| GitHub Actions Windows/Python 3.12 | [PR #1](https://github.com/wallgot/one-touch/pull/1) 헤드 51e46eb에서 [환경 스모크](https://github.com/wallgot/one-touch/actions/runs/52429190902) 및 [브랜치 경로](https://github.com/wallgot/one-touch/actions/runs/52429190925) success. CPython 3.12.10 x64 / Streamlit 1.69.0 / FastAPI 0.170.1 / Uvicorn 0.58.0; pip check, 단위 3/3, 실제 HTTP 및 UI 성공·실패 표시 통과. 과거 런너 증거이며 최종 팀 버전 확정 아님 |
| 팀원 4명 각 PC | 인수 확인 0/4; 12/31 실제 검증 예정 |

자동 확인은 후보 Python 3.12(팀 버전 확정 아님)에서 실제 두 서버·UI 호출을 시험한다. 기획서 커밋 88cb09f는 문서 변경이며 해당 커밋 독립 실행 기록 없음. 위 CI 세 직접 패키지 버전은 재현 후보이며 CI freeze의 전체 사전 설치 목록을 무조건 잠금 파일로 채택하지 않는다. 의존성 설치 후 8000/8501 포트가 비어 있을 때 `python tests/check_frameworks.py`로 재실행 가능. 자동 검사는 각 PC의 카메라·브라우저 및 실제 인수를 대체하지 않는다.

## 6. 4인 개별 인수표 — 12/31까지

| 항목 | 팀원 1 | 팀원 2 | 팀원 3 | 팀원 4 |
|---|---|---|---|---|
| 이름 / 기준 커밋 SHA | 미기록 | 미기록 | 미기록 | 미기록 |
| Python 버전·OS·설치 목록 일치 | 미확인 | 미확인 | 미확인 | 미확인 |
| 저장소 접근/clone 및 develop 기준선 | 미확인 | 미확인 | 미확인 | 미확인 |
| 가상환경 설치 및 pip check | 미확인 | 미확인 | 미확인 | 미확인 |
| FastAPI /health·/docs 정상 | 미확인 | 미확인 | 미확인 | 미확인 |
| Streamlit 화면 정상 | 미확인 | 미확인 | 미확인 | 미확인 |
| 실제 UI 버튼 연결 성공·종료 후 오류 표시 | 미확인 | 미확인 | 미확인 | 미확인 |
| smoke_http / 단위 검사 결과 | 미확인 | 미확인 | 미확인 | 미확인 |
| 웹캠·마이크·스피커 OS 접근 확인(후보 검증용) | 미확인 | 미확인 | 미확인 | 미확인 |
| 승인된 Supabase 연동 경로 / 합성 조회·권한 오류 확인 | 미확인 | 미확인 | 미확인 | 미확인 |
| 인수 여부 / 오류 해결 기록 | 미확인 | 미확인 | 미확인 | 미확인 |

12/30 기획서 제출 → 확정 역할분담·저장소 전담자 업무 인계 → 12/31 전담자 기준 커밋/버전 공지(필요 시 초기 환경 수정 PR 검토) → 4명 전원 동일 최종 기준선 인수 확인 → 이미 협의된 제품 기능·WBS·API 계약 확인 → 기능 브랜치 개발. 단위 검사/연결 확인은 사용자 요구사항 QA가 아니다. WebRTC/OpenCV, MediaPipe, LLM/STT/TTS는 별도 검증 후 선정하며 Supabase DBMS는 확정(실제 접속·SDK/스키마·권한 검증 전). 실내·안전한 정차 환경의 모의 시연만 진행한다.

문서: [Streamlit 챗 UI](https://docs.streamlit.io/develop/api-reference/chat) · [사진 캡처 위젯](https://docs.streamlit.io/develop/api-reference/widgets/st.camera_input) · [주기적 화면 갱신](https://docs.streamlit.io/develop/api-reference/execution-flow/st.fragment) · [FastAPI 시작하기](https://fastapi.tiangolo.com/tutorial/first-steps/) · [WBS](wbs_상세업무일정표.md) · [브랜치 운영](git-workflow_Git협업안내.md).

## 운영·AI MVP R14~R17 환경 준비 (12/31, 제품 구현 아님)

R14~R17은 전체 MVP 17건에 포함. Gemini 3.5 Flash-Lite 선정 승인의 실제 API 접근/usageMetadata·정확한 모델·응답 조건·쿼터 확인, Supabase 영속 저장·접속/스키마·조회 권한 검토, AP/PV·SC 입력 공유. 키는 백엔드 환경 변수에서만 사용, 실제 DB 덤프/로그/키를 커밋 전 제외 확인. 4인 인수 완료 후 1/4~5만 개발. [추가 명세](llm-observability_프롬프트응답및사용량관리.md).

R17의 화면 명칭은 A01 운영 대시보드, A02 AI 응답 및 호출 이력이다. A03 운영 및 데이터 관리 정책은 문서 기획만. 기존 4인 인수 기준·기술 후보·실제 개발일정 유지.

## Supabase 공동 DB 환경 추가 (확정, 12/31 실습 예정)
[DB 준비·배포·검증 절차](supabase-setup_Supabase공동DB준비.md)를 따른다. 기존 `requirements.txt` 및 서버 코드에 아직 Supabase SDK가 추가되지 않았으므로 `/health` 성공은 DB 연결 성공이 아니다. 우선 `supabase` Python SDK 및 패키지 호환성은 전담자가 별도 venv에서 검증하고 잠금 목록 합의 후에만 배포. 프로젝트 URL과 승인된 인증은 FastAPI 환경에만 설정한다. 환경변수 예시·값 없는 템플릿은 승인된 계약 이후 추가하고 실제 키를 공유하지 않는다. 팀 기준 DB 접근 경로·합성 데이터 테스트·권한 차단·전담자 DDL/삭제 기준을 확인한 후 인수 완료 판정.


## 교육 필수 M1~M4 공동설계 준비
[API](api-design_API설계서.md) · [DB](database-design_데이터베이스설계서.md). 12/31 팀 개발 DB의 ERD/DDL 후보·최소 접근, 합성 로그/정제/집계 계약 확인. uv/pandas/Redis는 가이드 제시, 정확한 버전·방식 검토; 코드/requirements/DDL은 본 단계 변경하지 않는다. 실제 제품 구현 1/4~5.

## TECH-03 재검증 게이트 (기존 pip/venv 안내는 과거 뼈대 기록)
Python 3.12.16 x64 / uv 0.13.15 확인. 새 uv 격리 환경 설치에서 PyPI DNS 11001 실패. 실제 전체 설치 → uv pip check → 장치 및 외부 연동 → 두 서버/UI 통합 → 검증된 버전 잠금 후 사용자 승인 → 팀원 배포 순서. 현재 uv.lock 없음. 기존 venv 설치 절차를 공통 배포 승인으로 해석하지 않는다.

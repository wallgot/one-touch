# 공동개발 착수 계획 및 준비 현황 (Development Kickoff) v2.0

> **v2.4 (2026-12-30)**: 최신 [서비스 기획서](service-plan-final_최종서비스기획서.md) 기준. MVP 17건과 M0~M9, 기존 개발 담당 및 일정은 유지. 하단 v2.4 보완사항이 화면 설계·산출물 관리의 최신 기준이다.

> **PL-14 (2026-12-29):** **MVP 총 17건 = 사용자 서비스 F번호 13건 + 운영·AI 품질관리 R14~R17 4건.** 모두 P0 필수 구현·QA. 원본 의견 46건(F01~F45+추가 의견 1건)은 역사적 모집단으로 그대로 유지하며, 6개 공통 요구사항과 M0~M9 필수 교육 평가 과제는 MVP 17건에 중복 합산하지 않는다. R14~R17 담당·협조 및 기존 일정의 변경은 없다.

> **TECH-03 (2026-12-29):** A안 기술 선정 승인. 전체 설치 DNS 실패, 실제 연동 미검증. 아래 과거 후보/기술 검토 표현은 선정 결정이 아닌 검증 과제로 읽으며, [TECH-03 기술스택 및 검증 기준](tech-stack_기술스택및검증기준.md)을 기술 결정 최신 기준으로 한다. 배포는 사용자 검증 결과 확인 후 별도 승인. MVP 17건·M0~M9·브랜드·역할·마감 불변.

> 2026-12-29 KST · 최종 기획서 v2.2(DB 확정 반영) 기준 · **준비 문서 작성 및 기존 자동검사 재확인 완료 / 실제 제출, 역할 인계, 4인 환경 배포, 전체 기술 설치·Supabase 연결 및 제품 구현은 미실행.** 공개 저장소는 역할명만 기록한다.
>
> 12/30(수) 제출 및 확정 역할 인계 → 12/31(목) 환경 배포·설계·기술 스모크·QA 준비 → 2027/1/4~5 제품 개발·통합·QA·모든 문서 및 발표자료 완료 → 1/6 발표·시연 전용. 50개 WBS, MVP 17건(F 13 + R14~R17 4), 브랜드 및 역할은 불변. 새로운 기능·브랜치를 지금 생성하지 않는다.

## 1. 현재 상태 및 근거

| 항목 | 상태 | 근거·다음 확인 |
|---|---|---|
| 4인 의견·원본 46건 및 MVP 17건(F 13 + R 4)/8개 묶음 | 확정 | [기능 목록](feature-list_기능목록.md), [역할분담](role-assignment-draft_역할분담예상안.md), 4개 추가 후보·23개 확장/후행·6개 공통 별도 |
| 5개 조사 영역 E01~E32 | 조사 및 사용자 승인 | [종합보고서](01-user-research_사용자리서치/planning-research-report_기획보완조사종합보고서.md); 실제 사용자 인터뷰·효능 미검증 |
| 제출용 기획서 v2.0(강사 양식·M0~M9 반영) | 작성 완료, 제출 전 | [최종 기획서](service-plan-final_최종서비스기획서.md), 오프라인 v2.0 제출본과 최신 원문 우선 |
| IA·와이어프레임·관리자페이지 | 문서 초안 작성, 상세 검토 전 | [IA](03-wireframe_와이어프레임/ia_정보구조도.md), [와이어프레임](03-wireframe_와이어프레임/wireframe_화면설계도.md), [관리자](06-back-office_관리자페이지/admin-page-spec_관리자페이지기획서.md); 12/30~31 팀 검수·보완 |
| 저장소 뼈대 | develop 반영, 이전 환경검사 통과 | [PR #1](https://github.com/wallgot/one-touch/pull/1), [환경 스모크](https://github.com/wallgot/one-touch/actions/runs/52429190902), [브랜치 경로](https://github.com/wallgot/one-touch/actions/runs/52429190925) |
| 공통환경·권한 | 4인 인수 0/4 확인 전 | 각자 GitHub 접근/쓰기 권한·버전·장치 확인 필요; 보호 설정 실제 적용 미확인(현재 변경 안 함) |
| 기술·API·DB·프롬프트 | A안 선정 승인, 실검증 전 | 선정 도구·실행 증거는 TECH-03; 연결·스키마·보존/권한·임계값은 검토 |
| 개발 및 QA | 미착수 | 제품 기능/실제 호출·로그/관리자 조회는 1/4~5, QA와 발표자료 1/5 종료 전 |
| 브랜치 | main, develop만 조회됨(12/29) | 개발 기능 브랜치 미생성; 승인된 작업 단위/검토자/공통 기준선 확인 후 1/4 분기 |

**환경검사 근거:** PR #1 헤드 `51e46eb`에서 두 자동검사 success. Windows runner CPython 3.12.10 x64, Streamlit 1.69.0 / FastAPI 0.170.1 / Uvicorn 0.58.0 설치·pip check, 클라이언트 단위검사 3/3, 실제 FastAPI 및 Streamlit 서버 접근, UI 연결 성공/실패 확인. 이는 해당 시점 실행 기록이지 최종 버전 잠금 또는 제품 QA가 아니다. 최종 기획 커밋 `88cb09f`는 문서 변경이며 해당 커밋에서 독립 자동검사 재실행 기록은 없다. 현재 develop과 초기 로컬 코드/requirements 7개 주요 파일 내용 일치 확인 후 12/29 로컬 번들 Python 3.12.16에서 문법 컴파일 7개 및 클라이언트 단위검사 3/3 재통과. 이 실행 환경에는 Streamlit/FastAPI/uvicorn이 설치되어 있지 않아 두 서버 재실행·팀 PC 인수는 하지 않았다. 팀원 PC(4/4)에서 재현해야 한다.

## 2. 진행 게이트와 당일 실행 순서

| 게이트 | 일정/주관 | 해야 할 일 | 통과 기준·실패 처리 |
|---|---|---|---|
| G0 제출/인계 | 12/30 제출 후, 팀장 | PDF 제출 확인, F/R/S·기획서/IA/와이어프레임 대조, 역할·일정·지원 필요 확인, 저장소 전담/대체 연락·검토자 지정 | 제출 확인/공동 인계 기록, 아닌 경우 대기 |
| G1 기준환경 | 12/31 오전, 저장소·통합 | Python 3.12.16 x64 / uv 0.13.15로 격리 환경 재현, Streamlit/FastAPI/uvicorn 및 필요한 후보 도구 설치, 두 서버·tests, pip check; 호환성 및 실제 연동 검증 후 버전 잠금 목록·기준 SHA 확정; 사용자 승인 전 공지/배포 보류 | 승인된 Python 정확한 버전, 재현 설치 목록, 실행/검증 결과·비밀값 제외한 설정, 필요 시 검토 PR |
| G2 4인 인수 | 12/31 오전~오후, 전원 | 사용자 검증 결과 승인 후 본인 PC에서 clone/pull, 가상환경, 같은 기준 SHA, 두 서버·UI 성공/백엔드 종료 오류, 단위/스모크, 카메라·마이크·스피커 권한 확인 | 4/4 실제 증거(실패 미완료), 전담자 오류 해결 지원. 기존 clone 덮어쓰기/환경 ZIP 복사 금지 |
| G3 실제 기술 검증·계약 (G2 배포 전 필수) | 12/31, 각 모듈 담당 + 전원 | D.2 후보 스모크(제품 구현 없음), S4~S6 디자인/모의 프로토타입/관리자 기획, D.3 최소 계약·샘플·경계·AP/PV·SC 결정, 7.1 QA 케이스, 마스터프롬프트 공통 확인 | 실제 검증 통과/실패·근거, 동일 샘플·계약 버전, 안전 실패 처리·검토자, 강사 산출물 검토. 미검증은 보류/이슈 기록 |
| G4 착수판정 | 12/31 오후 D.12 / 1/4 시작 전 재확인 | G0~3, 보호/권한·review 절차, F/R 작업카드·PR 계획·기준 커밋 확인 | 팀장·전담자와 전원 인수 확인 후에만 실제 기능 구현; 실패 시 장애 해결·팀장 범위 판단, 선택 기능 우선 보류 |
| G5 중간/최종 | 1/4 오후 / 1/5 오전 초반 | 4인 모듈 PR→develop 중간 통합; 1/5 기능 추가 동결→본 QA·회귀·문서·발표 동결 | 핵심 동작·실패·실측/모의 구분, R14~17 증거, 1/5 종료 전 최종 SHA. 1/6로 신규 개발·QA·문서 작성 이월 금지 |

> **12/31에 허용되는 작업:** 공통환경 설치·구성, 독립적/최소 후보 접근 스모크, 계약/디자인/샘플·QA 기록 양식, Git 실습(실제 브랜치 생성 필요 시 먼저 합의). 제품 소스 구현, 기능 완성 표기, 기능 브랜치 선제 생성은 하지 않는다.

## 3. 역할별 착수 전 준비물 및 인계

| 역할 / 확정 F번호 | 12/30 제출 후 준비 | 12/31 시험·설계 및 인계할 결과 | 검토자 |
|---|---|---|---|
| 팀장·AI/음성 / F17,F19,F20,F21 | 제출 확인·범위/마감·팀 지원 분담, AI 계정·접근/쿼터/비용 조건, 마이크·스피커 | 실제 텍스트 호출·요청/실제 모델·usage·오류/지연(합성 입력, 키 제외), STT/TTS 버튼·권한/실패, AP01/02·PV01·SC01/02·루브릭 확인, 공통 프롬프트; 통합 담당에 공급자 메타데이터 계약, 프런트에 호출/음성 상태 예시 | 통합/프런트·QA |
| 저장소·통합 / F08,F13,F16 | GitHub 접근/소유자 권한/보호·대체 연락 확인, 기준 환경/공유 자료 공지 | 후보 Python·의존성 잠금 검토, 4인 인수, 세션/이벤트/개입/대화/관리자 API·Supabase 스키마/접근 최소 계약, 모의 JSON, 로그/집계 스키마 후보 및 저장 실패 독립 경고(설계) | 팀장, 감지/프런트·QA |
| 감지 / F01,F02,F06,F15 | 웹캠/권한·장치, 기존 감지 후보 및 실패 기준 검토 | 연속 프레임·장치 해제·눈 관찰값/모의 징후·정상·감지 불가·지속/재발 시나리오, OpenCV 캡처 + MediaPipe Face Landmarker 선정 승인(실검증 전), WebRTC 미채택; [감지 모델 비교](motion-detection-review_동작감지모델검토.md), 관찰 가능 여부·타임스탬프·이벤트 ID·SC01~04 구조화 샘플을 통합/AI·UI에 인계 | 통합/프런트·QA, 팀장 |
| 프런트·QA / F09,F11 | IA·와이어프레임 S01-A~E, A01/A02 vs A03, 경고 우선/실패 문구 검토 | Streamlit 화면 모의 상태, 스피커 기본 경고·브라우저 재생 제한 확인, A01 KPI·누락·필터/A02 상세/빈 상태, 15개 QA ID 입력·기대·증거 양식. API 샘플로 UI 상태 설계하고 팀장과 R16 교차 평가 기준 맞춤 | 팀장/통합/감지 |

공통: 개인 GitHub 계정, VS Code(한국어 UI 선택), Git, 공지된 버전의 Python x64, 카메라·마이크·스피커·충전 환경, 독립 clone 및 venv, AI 개발 도우미 작동 여부(서비스 Gemini 계정과 별개), 본인 F/R 업무정의서. 초보자는 한 단계 실행→화면 확인→다음 단계, 전담자가 화면공유로 지원하되 팀원이 직접 명령·PR·검증을 수행한다.

## 4. 공통환경 배포 절차 (Windows PowerShell)

1. **전담자만** 깨끗한 기준선에서 후보 버전 설치·확인. 필요 시 환경 파일 변경은 팀 검토 후 PR. CI의 세 직접 의존성 버전은 재현 후보로만 사용한다. CI freeze 전체는 사전 설치 유틸리티를 포함할 수 있어 통째로 잠금 목록으로 삼지 말고 깨끗한 venv에서 `pip check`와 테스트 후 정확한 설치 목록을 정한다. 세 후보 기술 확정 후 필요 모듈 추가 시에도 전원 재현·검토.
2. 기준선 공지 템플릿(실제 12/31 값으로 채움): `develop SHA=미정; Python=미정; OS/아키텍처=미정; requirements 잠금 경로/해시=미정; 환경 변수명(값 제외)=미정; 실행/스모크 결과=미정; 지원창구=미정`. 개인별 GitHub 초대 수락과 권한 확인. 별도 공유 폴더는 팀에서 권한·관리자를 선택한 뒤만 사용.
3. **각 팀원**: 새 작업 폴더에서 최초 clone. 기존 clone은 첫 명령 전에 `git status`를 보고 수정사항 있으면 중단·전담자 확인. GitHub 웹 공개 읽기 가능과 PR push 권한은 별개다.

```powershell
git --version
py -3.12 --version
code --version
# 3.12는 검토 후보 - 전담자 공지 버전 확인 후 실행
git clone --branch develop https://github.com/wallgot/one-touch.git
cd one-touch
git rev-parse HEAD
git status
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m pip check
.\.venv\Scripts\python.exe -m pip freeze
```

최종 잠금 파일 승인 시 공지된 설치 명령/경로로 대체. `py`가 없으면 공지 버전의 Python 절대 경로를 사용, `code`가 없으면 VS Code 앱에서 one-touch 루트 열기. 기존 clone은 깨끗할 때 `git fetch origin`, `git switch develop`, `git pull --ff-only origin develop`, `git rev-parse HEAD`; 로컬 브랜치 없으면 `git switch -c develop --track origin/develop`. SHA가 공지와 다르면 무리하게 reset/삭제하지 말고 전담자 확인.

4. VS Code 터미널 2개, **둘 다 프로젝트 루트**.

| 터미널 | 명령 | 정상 기준 |
|---|---|---|
| 1. 백엔드 | `.\.venv\Scripts\python.exe -m uvicorn backend.main:app --host 127.0.0.1 --port 8000` | [health](http://127.0.0.1:8000/health)에서 status ok 및 service one-touch-backend, [Swagger](http://127.0.0.1:8000/docs) |
| 2. 프런트엔드 | `.\.venv\Scripts\python.exe -m streamlit run frontend/app.py --server.address 127.0.0.1 --server.port 8501` | [초기 화면](http://127.0.0.1:8501), 백엔드 연결 확인 클릭→FastAPI 연결 성공 |
| 3. 확인 | `.\.venv\Scripts\python.exe tests/smoke_http.py` 및 `.\.venv\Scripts\python.exe -m unittest discover -s tests -p "test_*.py" -v` | PASS, 3건 OK(현재 환경 테스트), 화면은 실제 수동 확인 |

터미널 1 Ctrl+C→Streamlit 연결 버튼 재클릭해 오류 표시→백엔드 재실행→성공 재확인. 두 서버 종료 후 8000/8501이 비었을 때만 `.\.venv\Scripts\python.exe tests/check_frameworks.py` 단독 실행(자체 서버 기동/종료). 포트 사용 중이면 전담자에게 확인, 다른 프로세스 강제 종료 금지. 웹캠/마이크/스피커 OS 권한을 실내에서 각각 확인. 장치·API 비밀값 없는 화면과 오류만 캡처.

## 5. 후보 결정과 최소 계약(설계 게이트)

| 결정할 사항 | 스모크 확인/책임 | 미확정 시 처리 |
|---|---|---|
| Python·패키지 | 3.12 계열 후보와 기존 3.15 환경 비교; 실제 패키지 접근/호환·venv·pip check·freeze·두 서버 / 통합 | 별도 호환 가능한 설치 경로 검토. 버전 미확정 상태에서 기능 개발 시작 금지 |
| 지속 웹캠 | 원본 로컬, 한 프로세스 소유권·연속 취득/생명주기·얼굴 미인지/눈 관찰값 / 감지 | 단일 사진 위젯은 연속 감지 대체 아님. 다른 후보·모의 범위 표시 |
| 생성형 LLM | Gemini 3.5 Flash-Lite 공식 ID 후보 `gemini-3.5-flash-lite`, 팀 계정 모델 list/get→최소 실제 호출, usageMetadata·modelVersion·오류·쿼터·약관 / 팀장 | 모델 ID/API·비용 확인 전 확정 금지. 사용할 수 없으면 승인된 다른 실제 모델 후보 검토, 고정 응답을 실제 생성으로 표기하지 않음 |
| 음성 | STT/TTS 각각 장치·실제 한국어 처리·재생/권한·비용/실패 / 팀장·프런트 | 버튼 STT 실패는 텍스트 대체, TTS 실패 표시; F09 기본 경고 독립 |
| 데이터 및 관리자 | Supabase 확정: 별도 팀 개발 프로젝트·SDK/접근 방식·합성 로그 insert/select·재시작 후 조회/중복/동시 쓰기 및 삭제·권한/오류 확인 / 통합·프런트 | 프로젝트/연결 실패는 BLOCKED(임의 SQLite 전환 금지). A01/A02 조회·운영 로그 요약(M5), A03 정책 문서만 |
| 감지 및 경고 | 정상/모의 눈 감김·지속/재발·권한/얼굴 불가, 임계값·중복/재안내·경고 지연 측정 조건 / 감지·통합·QA | 과장된 정확도/사고 예방 주장 금지; 값과 판정은 시험 후 결정 |

**공통 계약 카드(설계 후보, 실제 URL·필드·파일은 12/31 합의):**

| 인터페이스 | 최소 입력 → 출력 후보 | 인계 |
|---|---|---|
| 세션/상태 | session_id, started/ended, availability, state → 시각·장치·AI 상태 | 통합↔감지/프런트 |
| 감지 이벤트 | event_id, session_id, timestamp, observable, event_type, source(actual/mock), observation_summary → 처리 상태 | 감지→통합; 원본 영상 전송 금지 |
| 개입 정책 | event_id/요약, 지속/재발, session_id → intervention_id, alert_level, display_text, sound cue, recheck state | 통합→프런트; 기본 경고 즉시, LLM/TTS/DB 실패와 독립 |
| AI/음성 | trigger(user/event/test), session_id, event_id(해당 시), 비식별 text/context, AP/PV/SC → attempt_id, status, provider response/usage, source, latency, display/TTS 상태 | 팀장↔통합/프런트; 늦은 응답은 종료 세션 표시 금지 |
| 영속 로그·조회 | 실제 attempt ID, 시각, 모델, usage, 응답, 평가·필터 → call list/detail, counts, observed totals, missing counts | 통합↔프런트; 미제공 NULL, 실제 0과 구분. 접근 제한, A01/A02 |
| 오류·모의 입력 | code, message, state, source actual/mock/fallback, correlation ID → 표시/재시도·QA | 전원 공통; 정상/실패/감지불가·중복 샘플 적어도 1개씩 |

합성 예시(설계용, 실제 API 아님): `{"session_id":"SYN-01","event_id":"E-SYN-01","observable":true,"event_type":"suspected","source":"mock"}` → 기본 경고 독립 + 별도 실제 LLM 호출 경로. 모의 입력에서 실제 API를 호출한 경우 실제 호출로 별도 기록, 모의 응답·고정 안전 안내는 사용량 집계 제외. 계약 v0.x와 변경 이력, 승인 사람·일시, 정상/오류 예시를 공통 문서로 고정한다. [기술 구조](architecture_서비스기술구조.md) · [R14~R17](llm-observability_프롬프트응답및사용량관리.md) · [QA](07-qa_품질검증/README_QA검증안내.md).

### 설정·비밀값 준비 (미확정 이름은 후보)

| 항목 | 공통 설정/공유 방식 | 상태 |
|---|---|---|
| API_BASE_URL | 프런트 로컬 기본 http://127.0.0.1:8000; 필요한 경우 해당 터미널 환경변수 | 현재 연결 확인 코드 지원 |
| LLM 키 | 예: GEMINI_API_KEY (공급자/SDK 채택 후 키 이름 고정). 각자 승인된 키·사용 한도로 백엔드 프로세스에서만 설정, 화면/PR/카톡에 값 공유 금지 | 접근·예산·관리 책임 합의 전 |
| 모델 및 DB | 예: LLM_MODEL, SUPABASE_URL, 승인된 백엔드 전용 인증 환경변수(예: SUPABASE_SECRET_KEY; 다른 방식 검토 가능), 비식별 run_id 및 보존 정책 | 실제 선택·계약 후 확정 |
| 예제 설정 | `.env.example`은 현재 없음; 채택 후 실제 키 없이 변수명/예시값을 문서/검토 PR로 통일. `.env` 자동 로딩이 구현되어 있다고 가정하지 않음 | 12/31 검토 |
| 로컬 자료 | DB·로그·.venv·개인 설정·녹음/영상 원본은 공개 커밋 제외, Git staging 목록 수동 확인(확장자만으로 개인정보 보호 불충분) | 12/31 각 PC 확인 |

## 6. Git 협업 및 마스터프롬프트

[공동개발 마스터프롬프트 v1.1](development-master-prompt_공동개발마스터프롬프트.md)은 **AI 코딩 도우미의 공통 협업 규칙**이다. 서비스용 깨미 AP/PV 프롬프트와 구분한다. 12/31 계약·기준선 확정 후 전원이 최신 원문과 역할별 작업카드를 같은 순서로 읽고, 개발 도우미의 계획을 검토한 후 실제 변경한다. 비밀값·외부 데이터 첨부 금지. 도구에 자동 적용되는 루트 설정 파일은 만들지 않는다.

**작업 묶음/브랜치명 제안(미생성, 12/31 협의, 1/4 승인 후 개설):** 초보 협업·이틀 일정 때문에 4개 모듈 중심 분기, PR 제목/설명에는 모든 관련 F/R ID를 표시. 필요 시 별도 작은 수정 PR은 승인 후.

| 역할 | 브랜치 예시 | 작업 소유 경계 / 검토 |
|---|---|---|
| 감지 | feature/F01-camera-detection | 감지 모듈·자체 시험 / 통합·프런트 |
| 저장소·통합 | feature/R03-intervention-policy | FastAPI 공통 계약·개입, R14/R15 저장/집계, R17 읽기 API / 팀장·감지·프런트 |
| 팀장 | feature/R04-ai-voice | 실제 LLM/음성 어댑터, R14/R15 수신, R16 비교 / 통합·프런트 |
| 프런트·QA | feature/F09-streamlit-warnings | Streamlit 메인 UI·기본 경고, R17 UI, QA 기록 / 통합·팀장 |

위 파일 경계는 실제 계약 후 확정. `backend/main.py` 등 공통 진입점/requirements·계약은 전담자 통제, `frontend/app.py`는 프런트 담당과 통합 협의. 타인의 기능 파일을 AI에 일괄 재작성하게 하지 말고 변경 파일을 검토한다.

```powershell
# 1/4 전담자 공지와 팀 합의 이후에만
git status
git fetch origin
git switch develop
git pull --ff-only origin develop
git switch -c feature/<승인된-이름>
# 담당 범위 변경 / 단위 검사
git diff
git status
git add <검토한-파일>
git diff --cached
git commit -m "feat: Fxx/Rxx 작업 설명"
git push -u origin feature/<승인된-이름>
```

PR base develop, reviewer 작업자 외 1명 이상, F/R·테스트 실제/모의·오류/미해결·변경 파일·시연/실행 방법 포함. 초보는 작은 PR 실습을 화면공유로 수행, 실제 보호·브랜치-route 필수 검사 적용 여부 소유자와 확인. main/develop 직접 제품 개발·강제 push·다른 팀원 파일 덮어쓰기 금지. 최종 릴리스는 QA 이후 develop→main PR만. [Git 운영](git-workflow_Git협업안내.md).

## 7. 인수 확인표 (공개본 역할명, 실제 개인 결과는 비공개)

| 확인 항목 | 팀장·AI | 저장소·통합 | 감지 | 프런트·QA |
|---|---|---|---|---|
| GitHub 접근/쓰기(승인된 실습 포함)·지원 연락 | 미확인 | 미확인 | 미확인 | 미확인 |
| 공지 SHA, Python/OS/패키지·pip check | 미확인 | 미확인 | 미확인 | 미확인 |
| FastAPI /health,/docs 및 Streamlit UI 성공/실패 | 미확인 | 미확인 | 미확인 | 미확인 |
| smoke_http 및 단위검사 | 미확인 | 미확인 | 미확인 | 미확인 |
| 웹캠·마이크·스피커 권한(실내) | 미확인 | 미확인 | 미확인 | 미확인 |
| 역할 카드·계약·마스터프롬프트 이해, 후보/오류 기록 | 미확인 | 미확인 | 미확인 | 미확인 |
| 최종 인수(PASS/BLOCKED), 증거·일시 | 미확인 | 미확인 | 미확인 | 미확인 |

개별 회신 템플릿: 이름(비공개) / SHA / Python·OS / venv 및 pip check / health·UI 성공·실패 / smoke·단위 검사 / 장치 3종 / 역할·프롬프트 확인 / BLOCKED 내용·도움 요청 / 결과 증거 링크(키·개인정보 제거). 네 명의 통과 없이 4/4 표시하지 않는다. 과거 CI 통과와 별개다.

## 8. 공유 자료 관리

- 공통 필독: 최종 기획서 v2.2, 역할 확정안(비공개 실명 XLSX v2.0), 본 착수 계획·공동개발 마스터프롬프트, [WBS](wbs_상세업무일정표.md), [개발환경](development-setup_개발환경설치안내.md).
- 개발 중 참조: [기능 목록](feature-list_기능목록.md), [요구사항](requirements_서비스요구사항.md), [IA](03-wireframe_와이어프레임/ia_정보구조도.md), [와이어프레임](03-wireframe_와이어프레임/wireframe_화면설계도.md), [관리자페이지](06-back-office_관리자페이지/admin-page-spec_관리자페이지기획서.md), [브랜드](04-ux-ui_사용자경험디자인/brand-guide_브랜드가이드.md), [R14~R17](llm-observability_프롬프트응답및사용량관리.md), [QA 결과 기록](test-results_QA검증결과.md).
- 공개 GitHub: 설계·코드·비식별 샘플·PR·버전 기록. 팀 전용 저장소(선정/권한 검토 전): 실명 업무정의서, 4인 개별 인수/장애 및 평가 증거, 제출·발표 파일. API 키/실제 얼굴·음성 원본은 협업 채널에도 공유하지 않는다. 환경변수명·예제값만 공개. 개발 도우미에 개인정보/키/실제 로그 전체 입력하지 않는다.
- 과거 환경 교육 자료에 역할 '후보' 및 이전 기준 커밋이 남아 있으므로 v1.1 착수 계획과 최신 팀 공유 안내를 우선 사용한다. 실제 12/31 배포 SHA는 공지 후 첨부/갱신한다. 기획서 제출 완료, 각자 설치 완료, 제품 기능 QA 통과는 증거 확인 후만 상태 갱신.

## 8. Supabase 공통 DB 인수 (TECH-02, 12/31 예정)
[단계별 DB 준비·공유 절차](supabase-setup_Supabase공동DB준비.md)를 따른다. DB 확정에 따른 기존 D.2/D.3/D.10~12 수용 조건의 구체화이며 일자·업무 ID·역할은 그대로다. 저장소·통합 담당만 DDL 변경을 적용하고, 팀장 승인·QA 교차검증 후 적용 버전을 공지. 전원은 같은 스키마+합성 샘플로 각 PC의 UI/API/장치 및 승인된 DB 연동 경로를 확인한다. 권한이 없는 팀원에게 관리자 키를 나눠주지 않는다. 연결/권한 확인 0/4, 실제 클라우드 개설·DB 연결·테이블·키 발급 없음.


## M0~M9 착수 게이트 보완
12/30 강사 양식 v2.0 제출·추가 담당 제안의 팀 합의 및 M 카드 등록. 12/31 개발 전 운영 로그 필드·분모·정제 규칙, 3종 집계/요약 API, 3NF 논리/물리 ERD·권한, OPS01~04 정답·루브릭, A01/A02 화면 계약, 후보 uv/pandas/Redis 및 스트리밍/배포 수준 확인. 4인 동일 SHA/버전 및 실제 Supabase 합성 접속·Gemini 호출 스모크; 제품 개발 없음. 1/4~5 M 과제 실제 개발/검증, 1/5 종료 동결, 1/6 발표. 기존 13+4 범위 유지. [M 추적](course-milestones_필수평가과제추적.md).


## v2.4 — 착수 전 확인
1. 서비스 기획서 7개 목차 및 IA/User Flow/3개 핵심 와이어프레임 검토; F/R/M 대응, 기술스택 및 API/DB 설계 기준 유지.
2. Notion 산출물 목록·권한·링크 등록 방법 확인: 프런트·QA 담당(신규 관리 책임); 작성자별 등록, 팀장 최종 승인, 저장소 담당 원본 버전 일치.
3. 기존 설치·연동 검증 및 배포 승인 조건을 유지하며 실행 코드 개발은 1/4~5, 1/6은 발표·시연/제출 정리.

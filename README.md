# One Touch | 원터치

졸음운전 예방과 능동형 AI 안전 지원을 주제로 아이디어를 탐색하는 4인 팀 프로젝트의 공유 저장소입니다.

> **현재 단계(2026-12-29): 2차 회의 후 기능 의견 취합 및 서비스 기획서·IA·와이어프레임 v0.3 검토용 초안 작성.** 제품·서비스 제작 프로세스 1–7단계를 이행합니다. **1월 4–5일은 개발·QA·문서 완성, 1월 6일은 제출본 정리·발표자 준비 및 프로젝트 발표 전용일입니다.** 2차 회의에서 각 팀원의 필수·확장 기능 의견을 모아 12/29 점심에 함께 검토·선정하는 목표를 협의했습니다. 리서치 근거로 문제 정의와 페르소나를 검토하고 기능을 선정합니다. 최초 기획서 작성 후 역할과 세부 일정을 협의합니다. 사용자 지정 방향인 **챗봇 형태·실제 생성형 LLM 활용·요청 없는 능동 개입**을 초안에 반영했습니다. **Streamlit(프런트엔드)·FastAPI(백엔드)와 로컬 공통 구조는 필수 확정 사항**입니다. 저장소 및 개발환경 관리 전담 1인을 지정하되 성명은 협의합니다. 서비스명·개별 기능·MVP·나머지 기술·개인별 담당·서비스 외부 배포 여부는 팀 합의 전이며 초안과 양식은 완료된 산출물이 아닙니다.

## 프로젝트 기준

| 항목 | 내용 |
|---|---|
| 팀명 | 원터치(One Touch) |
| 참여 인원 | 4명 |
| 1차 프로젝트 기간 | 2027년 1월 4–6일 |
| 사전 기획 일정안 | 2026년 12월 28–31일 |
| 실제 개발·QA 및 전체 문서 작성 | **2027년 1월 4–5일, 5일 종료 전 완료** |
| 제출본 정리 및 프로젝트 발표 | **2027년 1월 6일 (개발·QA 제외)** |
| 필수 기술스택 | Streamlit(프런트엔드), FastAPI(백엔드) |
| 개발환경 배포 | 팀원 4인에게 동일 기준선과 설치·연동 안내 배포, 전담자 1인 지정 필요(미정) |
| 서비스 방향 (사용자 지정) | 챗봇 형태·실제 생성형 LLM 활용·감지에 따른 사용자 요청 없는 능동 개입 |
| 서비스명·캐릭터명 | 깨미 업, 깨미 등 후보 검토 중 |
| 수행 범위 | 사용자 리서치부터 QA까지 1–7단계, 소스코드 개발·최종 발표 |
| 8단계 | 데이터 분석은 이번 프로젝트에서 제외 |

참고 프레임워크: [PM이 관여하는 제품·서비스 제작 프로세스](https://yleeylee.notion.site/PM-2f72b0d658a6801e80d9ec80e9bf0f4d?pvs=25#2f72b0d658a6804b8458ffe1b75d7f3b) · [서비스기획의 시작과 끝, 사용자 이해하기](https://yleeylee.notion.site/2f72b0d658a6805a81b8e1c67f131111) · [AI 챗봇 화면구조분석 — Gemini 사례](https://yleeylee.notion.site/AI-4432b0d658a680e7bdfadb14cc1a3358).

## 일정 및 진행 현황

**[📅 WBS 상세 일정표 및 간트 차트 (49개 세부 업무)](docs/wbs.md)** — 날짜, 선행 관계, 담당자, 상태와 완료 기준을 관리하는 중심 문서입니다.

[프로젝트 일정·산출물 관리표](docs/project-plan.md)

| 단계 | 일정안 | 산출물/기록 | 상태 |
|---|---|---|---|
| 1. 사용자 리서치 | 12/28 | [리서치](docs/01-user-research/README.md) | 미착수 |
| 2. 데이터 모델링과 피처 기획 | 12/29 | **[페르소나](docs/01-user-research/persona.md)**, **[문제 정의](docs/01-user-research/problem-definition.md)**, [피처·데이터 기획](docs/02-feature-planning/README.md), [요구사항](docs/requirements.md) | 가설·검토용 초안 / 팀 합의 전 |
| 3. 와이어프레임 제작 | 12/30 오전 | **[IA](docs/03-wireframe/ia.md)**, **[와이어프레임](docs/03-wireframe/wireframe.md)** | v0.3 검토용 초안 / 합의 전 |
| 4. UX/UI 디자인 | 12/30 오후–12/31 오전 | [UX/UI 디자인](docs/04-ux-ui/README.md) | 미착수 |
| 5. 프로토타입 제작 | 12/31 오전 | [프로토타입·피드백](docs/05-prototype/README.md) | 미착수 |
| 6. 백 오피스 기획 및 운영 | 12/31 오후 | **[관리자페이지 기획서](docs/06-back-office/admin-page-spec.md)** | 미착수 |
| 개발·QA 사전 준비 | 12/29–31 | [설계·기술 검증](docs/architecture.md), [4인 개발환경 인수](docs/development-setup.md), 전담자 지정, [QA 계획](docs/07-qa/README.md) | 논리 설계 제안 / 기술 검증 전 |
| 개발 및 통합 | 1/4–5 오전 초반 최종 통합 | **[프런트엔드](frontend/) · [백엔드](backend/)** · [실행 안내](docs/development-setup.md) | 미착수 |
| 7. QA·수정·회귀 검증 | 1/4–5 | [QA 계획](docs/07-qa/README.md), [테스트 결과](docs/test-results.md) | 미착수 |
| 모든 문서 및 발표자료 작성·검수·버전 동결 | **1/5 종료 전** | 필수 산출물, [발표·제출 준비](docs/presentation/README.md) | 미착수 |
| 발표·제출본 정리 | **1/6** | 확정본 정리, 발표자 준비, 발표 | 미착수 |

1/6 발표일 및 1/5까지 기능·QA·문서 완료 조건을 고정합니다. 나머지 구체적인 일정과 담당은 팀 합의 후 갱신합니다. 12/25, 1/1 및 주말은 필수 작업일로 잡지 않았습니다.

## 필수 산출물

- [ ] [페르소나 정의서](docs/01-user-research/persona.md)
- [ ] [문제 정의서](docs/01-user-research/problem-definition.md)
- [ ] [IA](docs/03-wireframe/ia.md)
- [ ] [와이어프레임](docs/03-wireframe/wireframe.md)
- [ ] [관리자페이지 기획서](docs/06-back-office/admin-page-spec.md)
- [ ] [실행 가능한 소스코드 및 실행 안내](docs/development-setup.md)
- [ ] [QA 결과·미해결 한계 기록](docs/test-results.md) 및 [발표자료](docs/presentation/README.md)

페르소나와 문제 정의를 기능 선정의 선행 조건으로 삼습니다. 기존 필수 산출물 4종(IA, 와이어프레임, 관리자페이지 기획서, 소스코드)을 유지하며 모든 1–7단계의 수행 기록과 발표 자료를 1/5 종료 전 완료합니다. 관리자페이지의 실제 구현 여부는 기획·범위 협의 후 결정합니다.

## 로컬 개발 구조 및 환경 배포

```text
one-touch/ (프로젝트 루트)
├─ .git/       (복제 시 자동 생성되는 Git 이력, 별도 배포하지 않음)
├─ .github/    (PR 양식·자동 검사)
├─ .vscode/    (공통 실행 작업)
├─ backend/    (FastAPI 백엔드)
├─ frontend/   (Streamlit 프런트엔드)
├─ sql/        (SQL 자료 자리; DB 채택 미정)
├─ docs/       (기획·설계·회의록·WBS·실행 안내)
├─ tests/      (환경 연결 및 기능 검증)
├─ requirements.txt (공통 필수 패키지 초기 목록)
├─ .gitignore  (비밀값·개인 환경 제외)
└─ README.md   (프로젝트 안내)
```

- **[공통 개발환경 설치·실행·배포 안내](docs/development-setup.md)** — 기능과 무관한 연결 확인용 뼈대만 준비. 네 명 모두 같은 기준 커밋에서 독립 설치 후 연결 확인을 통과해야 본개발 시작. 자동 연결 확인 워크플로는 후보 Python 버전 실험용.
- **[저장소·개발환경 전담자 운영](docs/repository-management.md)** — 담당자 1인 지정 필요, 개인별 배정 미정. 저장소 소유권·관리 권한 설정과 팀 공유 완료 여부는 별도 확인.
- `sql/`은 폴더 구조만 맞춘 것이며 DB 사용·제품 저장 방식 확정이 아님. `.git`과 `.venv`는 각자 로컬에서 생성하고 복사해 공유하지 않음.

## 전체 저장소 트리 — 영문 실제 경로 / 한글 역할 병기

GitHub의 파일 목록에는 실제 영어 경로가 표시됩니다. 아래는 검토 PR 기준 **저장소에 추적된 전체 폴더와 파일**을 동일한 계층으로 펼친 한영 병기 안내입니다. 괄호 안의 한글은 읽기용 이름이며 실제 파일명이나 터미널 명령에 붙이지 않습니다. 실제 경로를 유지하여 실행 명령·링크·자동 검사가 깨지지 않도록 합니다. (.git/·.venv/는 로컬 생성이므로 별도 설명.)

```text
one-touch/  (원터치 프로젝트)
├─ .github/  (GitHub 운영 설정)
│  ├─ pull_request_template.md  (변경 검토 요청(PR) 양식)
│  └─ workflows/  (자동 검사 작업)
│     ├─ bootstrap-smoke.yml  (공통 개발환경 실행 자동검사)
│     └─ branch-policy.yml  (브랜치 경로 검사)
├─ .gitignore  (Git 공유 제외 목록)
├─ .vscode/  (VS Code 공통 설정)
│  ├─ extensions.json  (추천 확장 프로그램)
│  └─ tasks.json  (공통 실행 작업)
├─ README.md  (프로젝트 첫 안내)
├─ backend/  (백엔드 (FastAPI))
│  ├─ README.md  (백엔드 안내)
│  ├─ __init__.py  (Python 패키지 초기화)
│  └─ main.py  (백엔드 서버 시작점)
├─ docs/  (프로젝트 문서)
│  ├─ 01-user-research/  (01 사용자 리서치)
│  │  ├─ README.md  (사용자 조사 안내)
│  │  ├─ persona.md  (페르소나 정의서)
│  │  └─ problem-definition.md  (문제 정의서)
│  ├─ 02-feature-planning/  (02 기능 및 데이터 기획)
│  │  ├─ README.md  (기능 기획 안내)
│  │  └─ feature-selection-draft.md  (기능 선정 협의 초안)
│  ├─ 03-wireframe/  (03 정보구조 및 와이어프레임)
│  │  ├─ ia.md  (정보구조도(IA))
│  │  └─ wireframe.md  (화면 설계도)
│  ├─ 04-ux-ui/  (04 사용자 경험 및 화면 디자인)
│  │  └─ README.md  (UX/UI 디자인 안내)
│  ├─ 05-prototype/  (05 프로토타입)
│  │  └─ README.md  (시제품 및 피드백 안내)
│  ├─ 06-back-office/  (06 관리자페이지 기획)
│  │  └─ admin-page-spec.md  (관리자페이지 기획서)
│  ├─ 07-qa/  (07 품질 검증(QA))
│  │  └─ README.md  (품질검증 계획 안내)
│  ├─ architecture.md  (서비스·기술 구조 설계)
│  ├─ decision-log.md  (팀 의사결정 기록)
│  ├─ development-setup.md  (공통 개발환경 설치·실행·인수)
│  ├─ feature-list.md  (기존 F01~F45 기능 목록)
│  ├─ git-workflow.md  (Git 브랜치·PR 협업 안내)
│  ├─ meetings/  (회의록)
│  │  ├─ 2026-12-24-brainstorming.md  (12/24 1차 브레인스토밍 회의록)
│  │  └─ 2026-12-28-feature-planning.md  (12/28 2차 기능 기획 회의록)
│  ├─ presentation/  (발표 및 제출 준비)
│  │  └─ README.md  (발표·제출 안내)
│  ├─ project-plan.md  (프로젝트 일정·산출물 관리표)
│  ├─ repository-management.md  (저장소·공통환경 전담자 업무)
│  ├─ requirements.md  (서비스 요구사항)
│  ├─ service-plan-draft.md  (서비스 기획서 검토 초안)
│  ├─ service-plan-template.md  (서비스 기획서 작성 양식)
│  ├─ test-results.md  (검증 결과 기록)
│  └─ wbs.md  (WBS 상세 일정·업무분해표)
├─ frontend/  (프런트엔드 (Streamlit))
│  ├─ README.md  (프런트엔드 안내)
│  ├─ api_client.py  (백엔드 API 호출 모듈)
│  └─ app.py  (Streamlit 화면 시작점)
├─ requirements.txt  (공통 설치 패키지 목록)
├─ sql/  (SQL 자료 (DB 선정 전))
│  └─ README.md  (SQL 자료 안내)
└─ tests/  (검증 코드)
   ├─ .gitkeep  (폴더 유지용 빈 파일)
   ├─ check_frameworks.py  (두 서버 및 UI 연결 검증)
   ├─ smoke_http.py  (서버 HTTP 연결 검사)
   └─ test_api_client.py  (API 호출 단위 테스트)
```

**초보자용 빠른 길 찾기**: 일정은 [docs/wbs.md (WBS 상세 일정)](docs/wbs.md), 기획은 [docs/service-plan-draft.md (기획서 초안)](docs/service-plan-draft.md), 개발 시작은 [docs/development-setup.md (공통 개발환경)](docs/development-setup.md), 협업 방법은 [docs/git-workflow.md (Git 협업)](docs/git-workflow.md)에서 확인합니다. 로컬 `.git/`(Git 이력), `.venv/`(개별 가상환경)는 공유 대상이 아닙니다. **저장소 전담자는 폴더·파일 추가/삭제 PR에서 이 병기표도 갱신**합니다.

## 개발 브랜치 및 협업 규칙

- `main`: 최종 제출·시연용 안정본. 개발 기능을 직접 반영하지 않습니다.
- `develop`: 기능 통합 및 구현 검증 브랜치. 팀 합의 후 기능별 브랜치를 여기서 생성합니다.
- **[Git 브랜치 운영 가이드](docs/git-workflow.md)**: 분기, PR, 검토, QA, 릴리스 절차 및 보호 설정 안내.

## 자료 및 협업

- [1차 브레인스토밍 회의록 (12/24)](docs/meetings/2026-12-24-brainstorming.md)
- [2차 회의록 — 기능 의견 취합 및 기획서 협의 (12/28)](docs/meetings/2026-12-28-feature-planning.md)
- **[서비스 기획서 v0.3 검토용 초안](docs/service-plan-draft.md)** — 기존 v0.1에서 챗봇·생성형 LLM 조건 반영
- [서비스 기획서 작성 양식](docs/service-plan-template.md) — 작성 및 개정용
- **[기능 선정 및 의견 취합 대조표](docs/02-feature-planning/feature-selection-draft.md)** — F01~F45 전체와 초안 분류/요구사항·화면 연결, 4인 의견 취합 완료(별도 협의 자료), 최종 선정 미확정
- [기능 아이디어 45개 목록](docs/feature-list.md): 팀 선정 전, v0.2 분류 표시
- [결정 기록](docs/decision-log.md)

세부 업무 상태와 담당은 [WBS](docs/wbs.md)에서 갱신하고, 실제 제품 범위와 나머지 기술·개인별 역할은 팀 합의 후 기록합니다. 1/5 오전 초반 기능 추가를 동결하고, 1/5 종료 전 코드와 문서를 최종 확정합니다. 지연 시 선택 기능을 축소하고 QA와 필수 문서 시간을 확보하며 1/6으로 개발·QA나 문서 내용 작성을 이월하지 않습니다.

공개 저장소에 API 키, 얼굴 영상, 인터뷰·녹취 원본, 개인정보를 커밋하지 않습니다. 교육용 시제품은 실제 운전자 안전을 보증하지 않으며 시연·QA는 안전한 정차 또는 실내 모의 환경에서 수행합니다.

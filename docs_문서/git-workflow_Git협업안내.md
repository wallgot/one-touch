# Git 브랜치 운영 가이드

> 12/31 최종 기획서 제출 목표·공통환경 검증 및 별도 승인 후 배포·인수. 실제 기능별 작업은 합의된 범위에 한하여 1/4~5, 1/6은 발표·시연 전용. 이 안내는 제품 개발·배포 승인이 아니다.

2026-12-31 · v2.15 기준 공동개발 브랜치 운영 규칙. 현재 MVP·담당 역할은 확정되었고 개별 기능 브랜치는 아직 생성하지 않았다. 아래 명칭은 예시다.

## 브랜치 구조

```mermaid
flowchart LR
  M[main: 제출·안정본]
  D[develop: 통합·QA]
  F1["feature/camera-detection"]
  F2["feature/ai-voice"]
  FX["fix/ · docs/ · test/ · refactor/"]
  F1 -->|PR·리뷰| D
  F2 -->|PR·리뷰| D
  FX -->|PR·리뷰| D
  D -->|최종 통합시험·문서 검수 후 릴리스 PR| M
```

| 브랜치 | 역할 | 생성 기준 / 병합 대상 |
|---|---|---|
| main | 최종 제출·시연용 안정본 | 개발·QA 완료된 develop에서 릴리스 PR만 |
| develop | 개발 통합·통합시험·문서 확정 | 최신 main을 기준으로 생성; 기능별 PR 수신 |
| 작업 브랜치 | 아래 5개 접두어 중 하나 사용 | 최신 develop에서 분기 → develop |

## 브랜치 이름 규칙

브랜치 이름은 `접두어/작업-내용` 형식으로 작성한다. 작업명은 소문자 영문·숫자를 사용하고 단어는 하이픈(`-`)으로 연결한다. 이중 슬래시·공백·밑줄은 사용하지 않는다. `chore/`는 허용하지 않는다.

| 접두어 | 용도 | 예 |
|---|---|---|
| `feature/` | 새 기능 | `feature/camera-detection` |
| `fix/` | 오류 수정 | `fix/camera-reconnect` |
| `docs/` | 문서 수정 | `docs/update-git-guide` |
| `test/` | 테스트 코드 | `test/drowsiness-state` |
| `refactor/` | 동작은 그대로 두고 코드 구조 개선 | `refactor/split-utils` |

명명 규칙과 PR 병합 방향은 별개다. 모든 작업 브랜치는 팀 합의 후 개설하며, 관련 F/R/M/DEL 식별자는 PR 제목·설명과 작업 카드에 기재한다. `main`, `develop`은 기존 고정 브랜치로 예외이다. 환경·설정 오류는 성격에 맞게 `fix/` 등으로 분류하며, 분류가 애매하면 전담자와 협의한다.

Git 브랜치는 폴더가 아닌 동일 저장소의 서로 다른 커밋 계보다. develop/foo는 develop과 이름이 충돌하므로 사용하지 않는다. main·develop에 직접 push하지 않고 PR을 사용한다. main으로 기능 PR을 열지 않는다.

## 저장소 및 공통환경 관리 책임

- 저장소·통합 담당을 전담자 1인으로 지정. [전담자 운영 기준](repository-management_저장소전담자운영.md) 및 [공통 환경 배포·인수](development-setup_개발환경설치안내.md) 참조.
- 공통 뼈대·환경 안내의 문서 변경은 `docs/`, 오류 수정은 `fix/`로 구분한다. 제품 기능을 포함한 모든 작업 브랜치는 합의 후에만 생성한다.
- 네 명이 각각 clone하고 같은 기준 커밋에서 두 서버를 설치·실행·연동한 증거를 제출한다. 환경 파일·실제 키·개인 장치 설정을 복사하거나 공유하지 않는다.
- 전담자는 PR 검토 일정·통합·기준선 공지를 관리하며 타 팀원 리뷰를 대체하지 않는다.

## 기능 선정 이후 준비

1. [기능 의견 취합·선정 검토표](02-feature-planning_기능기획/feature-selection-draft_기능선정협의안.md)와 [기능 목록](feature-list_기능목록.md)에서 채택 기능·범위를 기록한다.
2. [요구사항](requirements_서비스요구사항.md), [WBS](wbs_상세업무일정표.md)에 수용 기준, 담당자, 검토자, 의존관계를 기록한다.
3. 아래 표에 합의 기능만 등록하여 브랜치를 실제 생성한다. 기능·역할은 확정되었으나 아래 브랜치 이름·작업 경계는 12/31 계약·팀 협의 및 1/4 착수 승인 후 확정·생성한다. [작업 묶음/4개 브랜치 예시](development-kickoff_공동개발착수계획.md) 참조.

| 기능/요구사항 ID | 작업·완료 기준 | 담당자 | 검토자 | 브랜치 | PR | 상태 |
|---|---|---|---|---|---|---|
| F01,F02,F06,F15 | 감지/재평가 | 감지 | 통합·프런트 | feature/camera-detection (예시) | — | 미생성 |
| F08,F13,F16 / R14,R15,R17 API | 개입·공통 API/저장·조회 | 저장소·통합 | 팀장·감지·프런트 | feature/intervention-policy (예시) | — | 미생성 |
| F17,F19,F20,F21 / R14,R15 수신·R16 | 실제 LLM·음성 | 팀장 | 통합·프런트 | feature/ai-voice (예시) | — | 미생성 |
| F09,F11 / R17 UI | Streamlit·경고·QA | 프런트·QA | 팀장·통합 | feature/streamlit-warnings (예시) | — | 미생성 |

## 팀원 작업 절차

[공동개발 마스터프롬프트](development-master-prompt_공동개발마스터프롬프트.md) + 역할 작업 카드로 AI 도구의 계획·변경 경계를 맞춘다. 실제 코딩은 1/4~5 승인 후에만.

최초 복제 또는 기존 clone에서:

```bash
git fetch origin
git switch develop
git pull --ff-only origin develop
# 아래 이름은 예시이며 실제 합의한 접두어·작업명으로 바꾼다.
git switch -c feature/camera-detection
# 파일 수정 및 실행·테스트
git status
git add <수정한-파일>
git commit -m "feat: Fxx 기능명"
git push -u origin feature/camera-detection
```

로컬 develop이 없는 경우 먼저 `git switch -c develop --track origin/develop`로 생성한다. 작업 중에는 최신 develop을 수시로 가져와 충돌을 해결한다. GitHub Pull Request에서 **base: develop**, compare: 본인 작업 브랜치를 선택한다. 리뷰어는 작업자가 아닌 팀원 1명 이상으로 한다. PR에는 범위, F/R ID, 변경·실행 방법, 테스트 결과, 미해결 사항을 적는다. 검토자와 작성자가 결과를 확인한 후 develop에 병합하며, 병합 뒤 develop을 다시 받아 통합시험한다.

## 통합·제출 게이트

- 공통 환경 준비 PR의 [연결 확인 검사](../.github/workflows/bootstrap-smoke.yml)는 Python 3.12 후보 환경에서 실제 서버 실행과 연결을 확인한다. 아직 팀 Python 버전·제품 기능을 확정하거나 4인 인수를 대체하지 않는다.

- 1/4~1/5: 선택한 기능별 구현·개별시험 → develop PR 및 통합·회귀시험. 1/5 오전 초반 기능 추가 동결.
- 1/5 종료 전: 채택 기능 동작 확인, [QA 결과](test-results_QA검증결과.md) 작성, IA·와이어프레임·관리자페이지 기획서·실행 가능한 소스코드·실행 가이드 및 발표자료 검수.
- 완료 여부 및 미해결 한계를 검토하여 develop → main 릴리스 PR을 연다. 검토 완료 뒤에만 병합하고 main에서 다시 실행·시연 버전을 확인한다.
- 1/6: 최종 제출본 정리와 발표 준비/발표만 한다. 개발·QA·문서 내용 작성을 이월하지 않는다.
- API 키·환경변수 실값, 얼굴·음성 원본, 개인정보를 공개 저장소에 커밋하지 않는다. 강제 push, 공용 브랜치 삭제 금지. 실내·정차 모의 시험만 실시하며 실제 안전을 보증하지 않는다.

## GitHub 보호 설정

운영 규칙만으로는 직접 push나 잘못된 PR의 merge를 기술적으로 차단하지 않는다. 저장소 관리자 설정이 필요하다.

- Settings → Rules → Rulesets → New branch ruleset: main 정확히 선택, Active, Require a pull request before merging, 승인 1명 이상 권장, Block force pushes, Restrict deletions.
- develop에도 동일한 PR·리뷰·강제 push/삭제 차단 규칙을 권장한다.
- main은 develop에서 오는 PR만 허용하도록 [branch-route 검사](../.github/workflows/branch-policy.yml)를 준비한다. PR 요구만으로는 feature → main PR을 막지 못한다. 관리자가 검사 성공을 확인한 후 main 및 develop 보호 규칙에서 `branch-route`를 필수 상태 검사로 등록해야 자동 차단된다. 이 검사는 브랜치 경로 및 develop 대상 PR의 접두어·작업명 형식을 확인하며 기능 QA와 코드 리뷰를 대신하지 않는다.
- 보호 적용 후 실제 허용 경로와 금지 경로를 확인한다. 검사와 보호가 실제 활성화됐는지는 저장소 설정에서 확인한다.

MVP 17건과 역할분담 1안, 기술스택 선정안은 유지한다. 설치·실연동 검증과 공동환경 배포는 별도이다. 저장소 보호 활성화·전담자 권한 및 기능 브랜치 생성 여부와 운영 규칙 존재를 구분한다.


## 강사 프로젝트 협업 규칙 (COURSE-01)
코드와 문서 모든 변경을 승인된 작업 브랜치 → develop PR → 다른 팀원 1인 리뷰/자동 검사 → 승인 후 merge; main 직접 push 금지. Task 노션 보드 M0~M9 등록, 반일 작업·담당·마감·검증, 아침/저녁 스크럼, 09:10 스프린트·16:30 회고·17:00 전체 미팅, 30분 막힘 공유, 제출현황 시트. 추가 담당은 합의 전 제안. 실제 브랜치·Task 생성은 별도 승인.

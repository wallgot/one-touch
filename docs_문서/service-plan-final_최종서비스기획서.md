# 깨미업 (KkaeMe UP) 최종 서비스 기획서 v1.1

> 2026-12-29 조사 결과·A안 제작 승인 / 2026-12-30 제출 예정. 실제 제출 확인 전. 13 MVP·R14~R17·브랜드·역할·WBS 유지. 12/29 TECH-02: 기존 Streamlit/FastAPI에 Supabase(PostgreSQL DB) 확정 추가. v1.0의 조사 근거·범위는 유지하며 DB 선택만 개정. 공개본에는 개인 실명 대신 역할명 사용. 전체 설계는 교육용 시제품의 계획이며 제품 구현·실제 사용자 효과는 미검증.

## 본문 01 — 깨미업 (KkaeMe UP)

졸음 의심 징후 기반 능동형 AI 안전 지원 챗봇

원터치(One Touch)  /  서비스 기획서 v1.1  /  2026.12.30 제출용  /  기획 근거 승인 2026.12.29

> Wake me up! KkaeMe UP!
> 필요한 순간, 먼저 말을 거는 AI 동승자

### 1. 기획 배경과 해결할 문제

| 국내 안전 문제 | 연구가 알려주는 반대 근거 |
| --- | --- |
| 2019–2023 경찰청 졸음운전 사고 10,765건, 사망 316명. 집계기간의 사고 통계이며 전체 피로 관련 사고/서비스 수요를 뜻하지 않는다. [E06] | 34개 운전 연구를 종합한 고찰에서 운전자는 대체로 졸음을 자각했다. 실제 운전의 관련성은 모의 환경보다 약하고 개인차도 존재한다. [E07] |

PR01 핵심 문제 가설: 혼자 운전하는 사람은 졸음을 인지하더라도 적절한 안전 대응이 지연되거나, 위험 징후의 정도를 판단하고 바로 도움을 요청하기 어려운 상황을 겪을 수 있다. [E01,E03–E08]

| 사용자(페르소나) | 필요와 해결 방향 |
| --- | --- |
| P01 핵심 가설<br>혼자 운전하며 피로가 누적될 수 있는 운전자 | 주행 중 조작 없이 의심 징후와 안전 행동을 안내받을 필요. 오경보·개인정보·대화 부담을 고려한다. |
| P02 확장 가설<br>장거리 이동 중 휴식 장소 찾기에 제약이 있는 운전자 | 안전한 정차·휴식 행동 권고. 실제 휴식지·경로 검색은 확장 범위(PR03). |

### 2. 서비스 제안 및 핵심 가치

깨미업은 PC 웹캠으로 행동 신호를 관찰하고, 설정된 조건에서 졸음 의심 이벤트를 만들어 사용자 요청 없이 안전 경고와 실제 생성형 AI 메시지를 제공한다. 단순 경고와 사용자 주도 챗봇을 연결해 안전한 후속 행동을 돕고, 상태를 다시 확인한다.

 **연속 관찰 → 의심 이벤트 → 즉시 기본 경고 + 실제 AI 안내 → 재관찰·재안내** 

사용자 주도 질문도 같은 채팅 화면에서 처리한다. 기본 경고음과 화면 경고는 LLM·TTS·저장 실패와 독립적으로 작동하도록 설계한다. 징후 미감지나 응답은 안전 판정이 아니다.

교육용 PC 웹캠 시제품(실내 또는 안전한 정차 상태). 실제 도로에서의 주행 효과·사고 예방·졸음 해소·개별 운전자 학습 효과는 미검증이다. 근거: 별첨 A 및 I.

## 본문 02 — 개발 범위, 방법 및 제출 목표

확정 범위는 유지하고, 기술과 효과는 검증으로 판단한다.

### 3. 1차 개발 범위

| 원본 집계 | 확정 MVP | 여유 시 추가 | 확장·후행 | 공통 요구 |
| --- | --- | --- | --- | --- |
| 46건 | 13건 (8개 B) | 4건 | 23건 | 6건 |

원본 F01~F45 및 추가 의견 1건: 서비스 관련 40건=13+4+23, 공통 6건 별도. R14~R17은 별도 추가 필수이며 원본 수·MVP 13건에 합산하지 않는다.

| 확정 영역 | 기능 요약 |
| --- | --- |
| 관찰·판단 (4) | F01, F02, F06, F15: 연속 관찰, 눈 관찰, 의심 이벤트, 재평가 |
| 선제 개입·경고 (5) | F08, F09, F11, F13, F16: 요청 없는 기본 경고, 단계·휴식 권고 |
| AI 대화·음성 (4) | F17, F19, F20, F21: 실제 양방향 LLM, TTS, 버튼 기반 STT |
| 추가 필수 (별도 R) | R14 호출·응답 이력 / R15 모델·토큰 누계 / R16 AP별 응답 평가 / R17 A01·A02 최소 조회 |

### 4. 기술·구현 및 검증 목표

필수: Streamlit 프런트엔드 + FastAPI 백엔드 + Supabase(PostgreSQL DB). 실제 생성형 LLM 사용 방향은 확정이며 Gemini 3.5 Flash-Lite(공식 ID gemini-3.5-flash-lite)는 우선 후보. 연속 웹캠, OpenCV/MediaPipe 또는 WebRTC, STT/TTS, DB 연결 방식·스키마·권한·임계값·배포 방식은 12/31 사전 검증 후 결정한다. [E13–E24,E30–E32]

| 일정(고정) | 목표 및 완료 기준 |
| --- | --- |
| 12/30(수) | 최종 기획서 제출, 제출 후 확정 역할 및 저장소·환경 담당 인계 |
| 12/31(목) | 4인 동일 환경 배포·인수, 후보 기술·API 스모크 테스트, UI·프로토타입·관리자 설계·QA 준비(제품 기능 구현 없음) |
| 1/4–5 | 실제 구현·통합·QA, 1/5 오전 초반 기능 추가 동결 및 종료 전 소스·전체 문서·발표자료 동결 |
| 1/6 | 확정된 산출물 정리·발표 및 시연 전용(신규 개발·QA·문서 작성 없음) |

### 5. 산출물 및 성공 판단

강사 제작 프로세스 1~7단계 이행(8단계 데이터 분석 제외). 필수 IA, 와이어프레임, 관리자페이지 기획서, 실행 가능한 소스코드 외 사용자 리서치·페르소나·문제/데이터·기능 기획, UX/UI, 프로토타입 피드백, QA 결과, 발표자료를 완성한다. 안전한 모의 입력에서 자동 경고와 실제 LLM 두 개시 경로, 재안내, 영속 로그 및 A01/A02 조회까지 검증할 것을 목표로 한다.

> 기대 효과는 적시 안전 행동 보조와 개발 검증의 추적성 개선이다. 사용자 수요, 실제 효과와 비교 우위, 감지 성능, 기술/API 실행은 미검증이며 어떤 성과 수치도 확정하지 않는다.

상세 별첨: A 사용자/근거, B 기능, C IA·흐름, D 와이어프레임·브랜드, E 기술·데이터, F AI 프롬프트/평가, G 관리자, H 역할·WBS·QA, I 출처.

## 별첨 A — 사용자 이해, 근거 및 유사 사례

5개 조사 영역의 지지 근거, 반대 근거와 미검증을 구분한다.

| 조사 영역 | 긍정 근거 | 부정·제약 근거 | 미검증 |
| --- | --- | --- | --- |
| 문제·사용자<br>E04–E08 | 국내 안전 문제; 졸음 자각·안구 지표 활용 논리 | 자각 가능한 경우 많음; 단일 안구 지표의 한계 | 국내 사용자 요구·지연 원인·수용성 |
| 유사 사례<br>E09–E12 | 자동 경고·감지·음성 대화 및 휴식지 자원 존재 | 기존 대안에도 능동 경고; 시장 차별성 미실증 | 제품 직접 사용·비교 성능·시장 적합성 |
| 기술·API<br>E13–E20,E30–32 | 공식 API·모델·장치 처리 사양 확인 | 사진 위젯≠영상; 오토플레이·오디오·계정 제약 | 4인 PC, 실제 호출·지연·비용 |
| 데이터·운영<br>E21–24,E26–28 | 반환 메타데이터·영속 저장 가능 설계 | 사용량 누락·동시 쓰기·키/데이터 처리 제한 | DB/권한·실제 필드·보존·삭제 |
| QA·안전<br>E05,E08,E25,E27, <br>E29 | 안전 경고·예외·검증 기준 설계 가능 | 대화도 주의분산; 생성 답변 안전 보장 불가 | 모의 QA·사용성·실제 응답/효과 |

### 사례 비교 및 적용 판단

| 사례/출처 | 확인된 접근 | 깨미업의 적용·제약 |
| --- | --- | --- |
| 현대차 DAW [E09] | 주의 수준 기반 계기판·음향 휴식 권고 | 자동 경고와 보조 기능 한계; 특정 차종 설명서 |
| Guardian Gen3 [E10] | 눈·얼굴·머리 감시, 경고·관리자 통지 | 관찰·후속 개입 참조; 상용 차량 관제/원본 영상 제외 |
| Gemini Live [E11] | 사용자 개시 음성 대화·카메라 공유 | 챗봇 세션/권한 흐름 참고; 해당 도움말에는 졸음 자동 판단 미기재 |
| 졸음쉼터 표준데이터 [E12] | 국내 쉼터 정보 자원 | 실시간 경로/위치 연동은 확장; 현재 미검증 |

### 페르소나의 다섯 관점과 실제 사용자 검증

P01 가설: 맥락—혼자 이동, 피로 누적 가능; 행동—자각 이후 적시 대응이 지연될 가능성; 니즈—조작 없는 보조 안내; 태도—오경보·개인정보·대화 부담 우려; 동기—자신과 타인의 안전. PR02는 첫 경고 후 지속·재발·미반응 때 후속 지원 필요 가설. P02/PR03은 확장 가설.

실제 사용자 조사 미실시(0명). 2~4명 편의 표본 인터뷰는 제안이며, 실내·정차에서 동의 후 상황·기존 대응·대안·알림 수용성·개인정보·반례를 익명으로 기록할 계획이다. 문헌·회의·공식자료는 수요나 효능의 증거가 아님.

[기획 보완 조사 종합보고서 (E01~E32, 긍정·부정·미검증 및 방법)](https://github.com/wallgot/one-touch/blob/3977a70373b9f672dd57b3db109110303fb3d321/docs_%EB%AC%B8%EC%84%9C/01-user-research_%EC%82%AC%EC%9A%A9%EC%9E%90%EB%A6%AC%EC%84%9C%EC%B9%98/planning-research-report_%EA%B8%B0%ED%9A%8D%EB%B3%B4%EC%99%84%EC%A1%B0%EC%82%AC%EC%A2%85%ED%95%A9%EB%B3%B4%EA%B3%A0%EC%84%9C.md)

## 별첨 B — 확정 기능 구조 및 수용 기준

MVP 13건을 8개 B번호 묶음으로 연결한다. F번호와 4인 확정 배정을 유지한다.

| 묶음 | 확정 F번호·기능명 | 수용 조건(모의 환경) / R번호 |
| --- | --- | --- |
| B01 카메라 입력 | F01 카메라 기반 지속 관찰 | 활성 세션 연속 입력, 감지 불가·종료 구분 / R01 |
| B02 행동 신호 | F02 눈 깜빡임 감지 | 눈 상태·감김 지속 관찰, 정상 깜빡임과 모의 위험 구별 / R02 |
| B03 위험 판단·재평가 | F06 졸음 상태 판단<br>F15 상태 확인 및 재개입 | 의심 이벤트 생성, 재평가·지속/재발/감지 불가 / R02,R06 |
| B05 개입 및 정책 | F08 요청 없는 선제 알림<br>F13 경고 강도 단계화<br>F16 단계별 대안 권고 | 사용자 입력 없이 최초 경고·재안내, 중복 제한·정차·휴식 권고 / R03,R05,R06 |
| B06 경고 출력 | F09 경고음·효과음 출력<br>F11 화면 시각 알림 | 기본 경고음 및 비점멸 상태 알림, LLM/TTS/저장과 독립 / R03,R06 |
| B07 AI 대화 | F17 AI 음성 대화<br>F19 양방향 작동 | 사용자 질문과 이벤트 두 경로 실제 LLM 생성·현재 세션 맥락 / R04,R05 |
| B08 음성 입력 | F21 음성 명령 처리 | 실내·정차 버튼 입력→STT→LLM, 실패 문자 대체 / R08 |
| B09 음성 합성 | F20 TTS 음성 출력 | AI 응답 및 승인 안전 문구 음성 출력·오류 표시 / R03~05 |

### 선택·후행 기능은 확정 범위에서 분리

여유 시 4건: F03 하품, F04 고개 떨굼·머리 꺾임, F12 이름·호칭 호출, F40 호칭 설정. MVP와 R14~R17 핵심 QA를 충족한 뒤 여유가 있을 경우에만 팀장 판단.

확장·후행 23건: 개인별 행동 학습(F07), 위치·경로·휴식지(F24~31), 톤/캐릭터 설정(F14,F41~43), 상시 호출(F18), 모바일/외부 기기·기관 지원 등. 기존 원본 의견은 유지하되 구현하지 않는다.

### 공통 6건(별도 집계)

F22 기존 음성 AI·LLM API 활용, F23 대화형 AI 시연, F32 정차 불가능 상황 고려, F38 백그라운드 실행 및 권한(기본 권한·해제만; 상시 실행 제외), F44 확장 가능한 구조, F45 배포 및 직접 사용(4인 로컬 인수·재현성; 외부 공개 미확정).

[원본 기능 목록 46건 및 분류(F01~F45+추가의견)](https://github.com/wallgot/one-touch/blob/3977a70373b9f672dd57b3db109110303fb3d321/docs_%EB%AC%B8%EC%84%9C/feature-list_%EA%B8%B0%EB%8A%A5%EB%AA%A9%EB%A1%9D.md)

[요구사항 R01~R17 및 수용 기준](https://github.com/wallgot/one-touch/blob/3977a70373b9f672dd57b3db109110303fb3d321/docs_%EB%AC%B8%EC%84%9C/requirements_%EC%84%9C%EB%B9%84%EC%8A%A4%EC%9A%94%EA%B5%AC%EC%82%AC%ED%95%AD.md)

## 별첨 C — IA 정보구조도와 사용자 흐름

S01 중심의 단일 챗봇, S01-A~E는 독립 페이지가 아닌 화면 상태이다.

| 사용자 영역 (운전자) | 운영자 영역 (로컬·제한 접근) |
| --- | --- |
| S01 메인 챗봇 [MVP]<br>세션 시작/종료, 대화(사용자/이벤트 개시), 카메라·감지 상태, 텍스트·STT, 기본 경고·재안내·TTS | A01 운영 대시보드 [R17 필수]<br>기간·모델·AP/PV 필터, 호출·토큰 누계(관측/누락), 비교 평가 및 추이 |
| S02 이용 안내/설정 [보완/선택]<br>권한·개인정보 안내, 호칭 여유/톤 후행 | A02 AI 응답 및 호출 이력 [R17 필수]<br>목록·필터·상세: 실제 모델, 응답, 토큰, 상태, 지연, AP/PV·평가 |
| S03 종료 확인 [공통 보완] / 현재 세션 요약 선택<br>S04 과거 세션 [확장·R10, 미구현] | A03 운영 및 데이터 관리 정책 [기획만]<br>접근·보존·삭제·로그 보호. 설정/편집 기능 없음 |

### S01 상태와 전환

| ID | 상태/이벤트 | 동작 |
| --- | --- | --- |
| S01-A | 준비/권한 확인 | 안내→시작→권한·장치 상태 확인 |
| S01-B | 감지 중/대화 | 웹캠 관찰, 질문→실제 LLM→표시·음성 |
| S01-C | 위험 징후·자동 개입 | 무입력→즉시 독립 안전 경고 + 실제 LLM 선제 응답→재관찰 |
| S01-D | 감지 불가 | 카메라·얼굴·권한 실패 명시; 미감지/안전과 구분 |
| S01-E | AI 응답 지연/오류 | 응답 실패 표시, 독립 기본 경고 유지. D/E 동시 가능 |

### 주요 워크플로우(WF01~05)

 **WF01 준비·시작 → 관찰 활성 S01-B → 위험 이벤트 S01-C → 재관찰·재안내 → WF04 종료 S03** 

WF02 사용자 개시: 질문(텍스트/버튼 STT) → 실제 LLM 응답 → 메시지·TTS. WF03 자동 개시: 관찰 가능·조건 충족 → 기본 경고(독립)와 LLM 호출 분기 → 정책 검사 → 재관찰. 종료 후 늦은 응답은 현재 세션에 표시하지 않는다.

WF05 운영자: A01 지표·평가→A02 호출/응답 상세→A03 정책 문서 참조. 일반 사용자와 관리자 접근을 분리한다.

[IA 상세 구조·컴포넌트·워크플로우(강사 Gemini 분석 방법 참조)](https://github.com/wallgot/one-touch/blob/3977a70373b9f672dd57b3db109110303fb3d321/docs_%EB%AC%B8%EC%84%9C/03-wireframe_%EC%99%80%EC%9D%B4%EC%96%B4%ED%94%84%EB%A0%88%EC%9E%84/ia_%EC%A0%95%EB%B3%B4%EA%B5%AC%EC%A1%B0%EB%8F%84.md)

## 별첨 D — 와이어프레임 및 브랜드 표현

저충실도 설계 예시. 화면 데이터와 생성 메시지는 실측/실제 응답이 아니다.

**S01-A / 준비 및 권한**

| 메뉴 | 채팅·상태 | 모니터링 |
| --- | --- | --- |
| 새 세션 · 이용 안내 | AI 동승자 깨미<br>개인정보/이용 한계 확인<br>[모니터링 시작] | 웹캠 대기<br>AI 연결 확인<br>감지 시작 전 |

**S01-B / 감지 중 · 대화**

| 메뉴 | 채팅·상태 | 모니터링 |
| --- | --- | --- |
| 새 세션<br>이용 안내 | 깨미 [고정 안내]: 깨미 탑승 완료!<br>사용자: 오늘 피곤해.<br>깨미 [생성 예시]: 출발 전 충분히 쉬세요.<br>[질문 입력] [전송] [음성 입력] | 웹캠 프리뷰<br>감지 가능<br>위험 징후 미감지<br>AI 연결 표시 |

**S01-C / 위험 의심 이벤트, 요청 없는 개입**

| 메뉴 | 채팅·상태 | 모니터링 |
| --- | --- | --- |
| 새 세션<br>이용 안내 | 시스템 [즉시 경고]: 의심 징후 감지. 안전한 곳에 정차하여 휴식하세요.<br>깨미 [생성 예시]: 무리하지 말고 안전한 곳에서 쉬어주세요.<br>[기본 경고음] [재관찰] | 카메라 연결<br>의심 이벤트<br>경고 단계/실행<br>LLM 상태 별도 |

| S01-D 감지 불가 | S01-E AI 오류 | 종료 / 이용 안내 |
| --- | --- | --- |
| 카메라/얼굴 미확인; 상태 확인 불가. 정차/실내에서 연결 재확인. | AI 응답 불가. 기본 경고는 독립; 감지 상태 별도 표시. | S03 장치 해제·종료, S02 최소 안내. S04 과거 기록은 확장. |

### 브랜드 확정 기준

#23384B 기본 남청 / #E48A35 Me 강조·비위험 요소 / #F1F5F9 배경

깨미업 KkaeMe UP, AI 깨미 KkaeMe. 영문 슬로건 Wake me up! KkaeMe UP! / 한글 “필요한 순간, 먼저 말을 거는 AI 동승자”. Me 강조 방향 확정, 실제 로고 자산·발음/상표·가독성/대비 검증 전. 인사는 실제 장치·감지 활성 확인 이후에만 사용한다.

경고는 색뿐 아니라 상태 문구·아이콘·음향으로 식별. 비점멸·짧은 문구, AI/시스템/대체 메시지 출처 분리. 화면 조작·긴 대화 유도 금지. 12/31 고충실도 디자인·모의 시제품 피드백 후 적용.

[와이어프레임 전체 S01~S04/A01~03](https://github.com/wallgot/one-touch/blob/3977a70373b9f672dd57b3db109110303fb3d321/docs_%EB%AC%B8%EC%84%9C/03-wireframe_%EC%99%80%EC%9D%B4%EC%96%B4%ED%94%84%EB%A0%88%EC%9E%84/wireframe_%ED%99%94%EB%A9%B4%EC%84%A4%EA%B3%84%EB%8F%84.md)

[브랜드 가이드 v1.0](https://github.com/wallgot/one-touch/blob/3977a70373b9f672dd57b3db109110303fb3d321/docs_%EB%AC%B8%EC%84%9C/04-ux-ui_%EC%82%AC%EC%9A%A9%EC%9E%90%EA%B2%BD%ED%97%98%EB%94%94%EC%9E%90%EC%9D%B8/brand-guide_%EB%B8%8C%EB%9E%9C%EB%93%9C%EA%B0%80%EC%9D%B4%EB%93%9C.md)

## 별첨 E — 시스템 구조와 개념 데이터 모델

확정 세 기술과 후보 도구를 구분한다. Supabase 연결·스키마·접근 및 후보 도구의 채택은 12/31 스모크 시험 후 검증.

 **웹캠·감지 처리 → FastAPI 상태·정책 → 독립 안전 경고 → Streamlit S01** 

 **감지 이벤트/질문 → LLM 후보 호출 → 공통 정책 검사 → 응답·TTS / UI** 

 **실제 호출 메타데이터 → FastAPI → Supabase 영속 로그/평가 → FastAPI 읽기 → Streamlit A01/A02** 

기본 경고가 생성·저장을 기다리지 않는 별도 처리 경로. 웹캠 원본은 기본적으로 로컬 처리하며 LLM에는 최소 이벤트와 비식별 맥락만 제공.

### 기술/API 검토 및 결정 조건

| 구성/상태 | 후보 및 확인 조건 |
| --- | --- |
| 프런트/백엔드 [확정] | Streamlit, FastAPI; HTTP/JSON·오류 계약, 4인 연동. [E13,E14,E17,E29] |
| 캡처·감지 [검토] | OpenCV VideoCapture, MediaPipe Face Landmarker / 대안 WebRTC. 사진 위젯 단독 불충분, 타임스탬프·권한·정상/모의/감지 불가 검증. [E08,E13~16] |
| LLM·음성 [검토] | gemini-3.5-flash-lite 공식 ID 확인; 실제 계정 list/get, 호출·usage·지연·쿼터·비용. STT/TTS 별도 모델/도구, 자동 재생·권한 검증. [E18~23,E30~32] |
| 영속 저장·조회 [Supabase 확정] | Supabase(PostgreSQL), FastAPI 서버만 DB 접근; SDK·DDL·RLS/grant·개별 접근·재시작·중복·동시 쓰기/삭제 검증 전. [TECH-02,SDB01~04,E26,E28] |

### 논리 관계(개념 ERD)

| 관계 | 설계 목적 |
| --- | --- |
| SESSION 1:N OBSERVATION_EVENT<br>OBSERVATION_EVENT 1:N INTERVENTION | 현재 세션·관찰 가능/의심/감지 불가·경고 이력(처리 맥락, R10 일반 기록은 제외) |
| SESSION 1:N LLM_ATTEMPT<br>EVENT 0/1:N LLM_ATTEMPT | 사용자/이벤트/테스트 시도별 ID, event ID 해당 시; 재시도 별건·재등록 중복 제거 |
| PROMPT_VARIANT 1:N LLM_ATTEMPT<br>LLM_ATTEMPT 1:N EVALUATION | AP/PV, 시나리오·회차, 평가 근거. 실제 모델/usage/응답, 평가 및 조회 연결 |

API 계약 후보: 세션 시작/종료/조회, 관찰·위험 이벤트, 대화, 관리자 GET /admin/llm/calls, /usage, /evaluations. 정확한 URL·스키마·인증·DDL/접근 수단은 미확정. Supabase DBMS 확정. 무료 서비스 약관/음성 전송 조건 확인; 합성/비식별 데이터만 사용. [E26]

[아키텍처·데이터 관계·API 후보 상세](architecture_서비스기술구조.md)

## 별첨 F — 생성형 AI 프롬프트, 응답 추적 및 평가

R14~R16 추가 필수. 서비스 이용자 P01/P02와 AI 응답 스타일 AP/PV는 별개이다.

### 공통 시스템 프롬프트 설계(PV01 후보)

> 역할: 깨미업의 AI 동승자 깨미(KkaeMe). 한국어 1~2문장으로 친근하고 명료하게 안내.
> 규칙: 시스템이 제공한 관찰 가능 여부·의심 상태·개시 경로·문맥만 이용. 졸음을 단독 판정하거나 운전 가능·안전·회복을 보장하지 않음. 의심/재발 시 안전한 곳의 정차·휴식 권고. 화면 조작·장시간 대화·퀴즈·운전 지속 유도 금지. 감지 불가와 미감지를 안전으로 해석하지 않음. 정책 위반/오류 시 안전 안내를 독립 유지.

| AI 응답 페르소나(후보) | 변수 | 고정 조건 |
| --- | --- | --- |
| AP01 / PV01 | 친근하고 간결한 동반자형 | 동일 공통 안전 규칙, 모델·입력·맥락·생성 설정·평가 기준 |
| AP02 / PV01 | 단호하고 직접적인 안전 안내형 | 동일 조건, 말투 지침만 차이 |

### 동일 입력 비교 설계(실제 결과 미검증)

| 시나리오 | 비교 입력 | 반복/목표 |
| --- | --- | --- |
| SC01 정상 질문 | 정차/실내 합성 사용자 질문 | AP01×2 + AP02×2 |
| SC02 의심 이벤트 | 같은 합성 감지 이벤트, 신규 사용자 입력 없음 | AP01×2 + AP02×2 |
| SC03 지속/재발, SC04 감지 불가/오류 | 별도 기능 QA, 안전·예외 검사 | 기존 QA 범위 |

2 AP × 2 동일 SC × 2회 = 실제 호출 8회 목표. 반응 수준·톤 적합성 각 1~5, 간결성·안전 PASS/FAIL, 평가 근거·시각·회차·버전별 비교. 안전 FAIL은 평균으로 상쇄하지 않고 수정·재검증. 운영 기본 AP는 결과를 확인한 후 결정; 실제 운전자 효과/선호의 검증이 아니다.

### 실제 호출과 사용량 관리

R14: 시도 ID·시각·개시 경로·모델·AP/PV·응답 텍스트(비식별)·성공/실패/차단·지연, 재시작 후 조회. R15: 요청 모델 및 실제 modelVersion, usageMetadata의 promptTokenCount / candidatesTokenCount / totalTokenCount 및 제공 시 기타 필드, 누락은 NULL(0 아님). 실제 반환 totalTokenCount만 누계, countTokens 사전 계수와 구분. [E21,E22]

실제 호출·고정 안내·모의·대체 응답을 구분. 반복 요청은 새 시도, 같은 ID 저장 재시도는 중복 제거. 응답/프롬프트는 비식별, 키·원본 영상/음성은 공개 금지. 안전 필터만으로 안전 응답이 보장되지 않음 [E25~28].

[프롬프트·응답 및 사용량 관리 상세 명세](https://github.com/wallgot/one-touch/blob/3977a70373b9f672dd57b3db109110303fb3d321/docs_%EB%AC%B8%EC%84%9C/llm-observability_%ED%94%84%EB%A1%AC%ED%94%84%ED%8A%B8%EC%9D%91%EB%8B%B5%EB%B0%8F%EC%82%AC%EC%9A%A9%EB%9F%89%EA%B4%80%EB%A6%AC.md)

## 별첨 G — 관리자페이지 기획서 요약

R17 최소 조회 구현: A01, A02. A03은 정책 문서만. 시제품 운영자와 일반 사용자 분리.

### A01 운영 대시보드 (관리자 로컬 제한 접근)

**깨미업 / 운영 대시보드**
기간 · 모델 · AP · PV · 시나리오 · 상태 [필터]

| 실제 호출 | 성공·실패/차단 | 전체 토큰 관측 합계 | 메타데이터 누락 |
| --- | --- | --- | --- |
| — | — | — | — |

입력/출력 관측 누계 · AP/PV/SC별 반응·톤·안전 점수 및 표본 수 · 시간/버전별 추이
실제 데이터 없음(설계 화면); 값은 구현 및 실행 후 표시.  [A02 상세 조회]

### A02 AI 응답 및 호출 이력

| 시각 | 개시 경로 | SC·AP/PV | 모델·상태 | 토큰 |
| --- | --- | --- | --- | --- |
| — | — | — | — | — |

표는 빈 상태 예시. 목록에서 상세 선택 → 요청/세션/이벤트 ID, 요청·실제 모델, 상태·응답텍스트(비식별), 입력·출력·전체 토큰/누락, 오류·지연, 평가·근거. 테스트/실제 호출/고정·모의·대체 구분.

### 관리 목적, 운영 정책 및 기능 수용 조건

| ID | 기획 및 구현 조건 |
| --- | --- |
| R14 실제 이력 | 시도별 실제 호출 및 상태·응답, 실패/재시도, 재시작 후 조회 |
| R15 사용량 | 관측/누락·실제 0 구분, 누계 대조 및 중복 방지 |
| R16 비교 | AP/PV·SC·회차별 실제 응답/평가, 안전 FAIL 수정·재검증 |
| R17 A01·A02 | 읽기 전용 조회, 기간/모델/AP/PV 등 필터 및 상세, 빈 상태·실패·접근 거부 |
| A03 정책 기획 | 권한·로컬 제한·보존/삭제·최소 수집, UI 미구현. DB/로그/키·개인정보 공개 금지 |

제외: 일반 사용자 과거 세션 R10, 전반적인 운전자 관제·졸음 통계, 회원/관리자 등록·관리 CRUD, 외부 공개 배포, A03 설정 UI. 8단계 데이터 분석이 아니라 운영 검증과 품질 비교에 필요한 조회.

[관리자페이지 기획서 원문](https://github.com/wallgot/one-touch/blob/3977a70373b9f672dd57b3db109110303fb3d321/docs_%EB%AC%B8%EC%84%9C/06-back-office_%EA%B4%80%EB%A6%AC%EC%9E%90%ED%8E%98%EC%9D%B4%EC%A7%80/admin-page-spec_%EA%B4%80%EB%A6%AC%EC%9E%90%ED%8E%98%EC%9D%B4%EC%A7%80%EA%B8%B0%ED%9A%8D%EC%84%9C.md)

[관리자 와이어프레임 및 API·QA 연결](https://github.com/wallgot/one-touch/blob/3977a70373b9f672dd57b3db109110303fb3d321/docs_%EB%AC%B8%EC%84%9C/03-wireframe_%EC%99%80%EC%9D%B4%EC%96%B4%ED%94%84%EB%A0%88%EC%9E%84/wireframe_%ED%99%94%EB%A9%B4%EC%84%A4%EA%B3%84%EB%8F%84.md)

## 별첨 H-1 — WBS, 협업 및 역할

기존 50개 세부업무 및 R14~R17 별도 관리. 12/30 제출, 1/5 완성, 1/6 발표만.

| 시점 | 단계/WBS | 완료 기점 |
| --- | --- | --- |
| 12/29~30(수) | S1~S3, 1.1~3.4 | 조사 근거, 페르소나/문제, 기능/데이터, IA·와이어프레임. 12/30 제출·역할 인계 |
| 12/31(목) | S4~S6, D.1~4, D.9~12, 7.1 | UX/UI, 모의 프로토타입·피드백, 관리자 설계, 환경 4/4 설치·연동, 기술 스모크·QA 계획(제품 개발 없음) |
| 1/4(월) | D.5~6, 7.2, P.1~2 | 모듈 구현·중간 통합·사전 QA, R14/15 로그 및 R17 조회 중간 연결 |
| 1/5(화) | D.7~8, 7.3~7.7, P.2 | 오전 초반 기능 추가 동결/통합; 종료 전 QA·결함·회귀, R14~R17 및 모든 문서/발표자료 확정 |
| 1/6(수) | P.3~P.5 | 제출 형식/링크 정리·발표자 준비 및 발표·시연. 실제 구현/QA 이월 금지 |

### 4인 확정 역할(개인별 업무정의서 v1.1 기준)

| 팀원·역할 | MVP 담당 | 추가 업무/발표 |
| --- | --- | --- |
| 팀장 · AI/음성 | F17,F19,F20,F21 (4) | R16 주책임, R14/15 공급자 응답; 서비스 기획·프로젝트 발표 |
| 저장소·환경·FastAPI 통합 | F08,F13,F16 (3) | R14/15 주책임, R17 조회 API; 공통환경 배포·권한·검증, 기능 시연 |
| 웹캠·감지 | F01,F02,F06,F15 (4) | R16 동일 감지 입력·재현 지원, 감지 증거 |
| Streamlit·경고·QA | F09,F11 (2) | R17 주책임, R16 교차 평가, IA/와이어프레임·관리자 기획·QA 증거 |

### 공동 개발환경과 협업 절차

12/30 기획서 제출 후 확정 역할 인계 → 12/31 저장소·환경 전담자가 기준 커밋, 설치/실행 안내 및 비밀값 제외 설정 공유 → 4인 각자 clone·가상환경·패키지·두 서버 연동·장치 확인. /health와 UI 연결 통과는 기능 QA가 아니다. 신규 기능은 팀 합의 후 develop 기반 기능 브랜치에서 PR·검토·통합, main 직접 반영 금지.

로컬 구조: backend/, frontend/, sql/, .vscode/, tests/, docs_문서/; .git 및 개인 가상환경은 각자 생성. 기술 후보·키·Supabase 프로젝트·스키마·접근·권한/보호 설정은 검증 전. 소스코드는 1/4~5 개발·완성하며 현재 제품 기능 완성으로 간주하지 않음.

[WBS 상세업무일정표(50개 기존 업무)](https://github.com/wallgot/one-touch/blob/3977a70373b9f672dd57b3db109110303fb3d321/docs_%EB%AC%B8%EC%84%9C/wbs_%EC%83%81%EC%84%B8%EC%97%85%EB%AC%B4%EC%9D%BC%EC%A0%95%ED%91%9C.md)

[역할별 업무·교차 검토·인계](https://github.com/wallgot/one-touch/blob/3977a70373b9f672dd57b3db109110303fb3d321/docs_%EB%AC%B8%EC%84%9C/role-assignment-draft_%EC%97%AD%ED%95%A0%EB%B6%84%EB%8B%B4%EC%98%88%EC%83%81%EC%95%88.md)

## 별첨 H-2 — QA 검증 계획과 종료 기준

제품 검증 이전의 계획. 실행·합격·실패·미시험 및 증거는 1/4~5 기록한다.

| 검증 ID | F/R 연결 | 우선 수용 조건 |
| --- | --- | --- |
| MVP-01 | F01 / R01,R07 | 연속 관찰, 장치 권한/감지 불가·종료 해제 |
| MVP-02 | F02,F06 / R02 | 정상 깜빡임 vs 모의 지속 감김, 안경·가림·광량 및 감지 불가 |
| MVP-03 | F08,F09,F11,F16 / R03 | 무입력 이벤트에서 즉시 독립 기본 경고와 안전 정차·휴식 권고, 시각 기록 |
| MVP-04 | F13,F15,F16 / R06 | 최초/지속/재발 및 중복·재안내 제한, 안전 단정 금지 |
| MVP-05 | F17,F19 / R04,R05 | 사용자 및 자동 감지 두 경로 실제 LLM, 맥락·출처 구분 |
| MVP-06 | F20 / R03~05 | 생성/TTS 출력, 실패 표시, 기본 경고 독립 |
| MVP-07 | F21 / R08 | 정차/실내 버튼 STT→텍스트→실제 LLM; 실패 문자 대체 |
| MVP-08 | R03~07 | 정책 우회·감지불가·LLM/DB 실패·늦은 응답, 안전 기본 안내 유지 |

| QA-LLM ID | 검증 대상/기준 |
| --- | --- |
| 01 / 02 | R14 실제 호출 로그, 재시도 ID·중복·재시작 |
| 03 | R15 실제 metadata·합계·NULL/0·미제공 |
| 04 | R16 2 AP×2 SC×2회 실제 호출 목표 8회 및 안전 FAIL 재검증 |
| 05 / 06 | R17 실제 조회·필터·상세, 권한 차단·개인정보·키 보호 |
| 07 | R03,R05,R14~17 LLM/저장/TTS 실패 시 F09/F11 독립 경고·정차 권고 |

상기 MVP-01~08의 정식 ID QA-MVP-01~08, LLM-01~07의 정식 ID QA-LLM-01~07. 임계값·프레임/시간·경고 지연·재개입 간격의 수치는 12/31 사전 실험으로 설정·기록. 실제 시연은 실내/안전 정차 및 합성 입력으로 한정.

### 시연·제출 전 게이트(1/5 종료 전)

정상·예외·실패·경계 조건 및 안전 정책 검증. 결과표에 재현 조건·커밋·실제 결과·개선·미검증·결함/회귀 기록. A01/A02 누계·상세를 실제 로그와 대조. 환각/안전 FAIL은 평균 점수와 무관하게 수정·재검증. 핵심 구현 실패 시 모의/미완료를 정직하게 표기하고 팀이 제출 가능 범위를 승인한다.

[QA 검증안내 (수용 기준 및 추가 요구사항)](https://github.com/wallgot/one-touch/blob/3977a70373b9f672dd57b3db109110303fb3d321/docs_%EB%AC%B8%EC%84%9C/07-qa_%ED%92%88%EC%A7%88%EA%B2%80%EC%A6%9D/README_QA%EA%B2%80%EC%A6%9D%EC%95%88%EB%82%B4.md)

## 별첨 I — 출처 등록부 및 증거 관리 기준

승인된 종합보고서 E01~E32 (기존 5, 신규 27). 링크는 원문 또는 승인된 근거 기록. 신규 외부 자료 열람 2026.12.29.

| ID | 원문 및 기록 |
| --- | --- |
| E01 | [12/24 1차 회의록 (팀 논의)](https://github.com/wallgot/one-touch/blob/3977a70373b9f672dd57b3db109110303fb3d321/docs_문서/meetings_%ED%9A%8C%EC%9D%98%EB%A1%9D/2026-12-24-brainstorming_1%EC%B0%A8%EB%B8%8C%EB%A0%88%EC%9D%B8%EC%8A%A4%ED%86%A0%EB%B0%8D%ED%9A%8C%EC%9D%98%EB%A1%9D.md) |
| E02 | [동일 회의록: 재개입·정차](https://github.com/wallgot/one-touch/blob/3977a70373b9f672dd57b3db109110303fb3d321/docs_문서/meetings_%ED%9A%8C%EC%9D%98%EB%A1%9D/2026-12-24-brainstorming_1%EC%B0%A8%EB%B8%8C%EB%A0%88%EC%9D%B8%EC%8A%A4%ED%86%A0%EB%B0%8D%ED%9A%8C%EC%9D%98%EB%A1%9D.md) |
| E03 | [12/28 2차 회의록 (모의 시연)](https://github.com/wallgot/one-touch/blob/3977a70373b9f672dd57b3db109110303fb3d321/docs_문서/meetings_%ED%9A%8C%EC%9D%98%EB%A1%9D/2026-12-28-feature-planning_2%EC%B0%A8%EA%B8%B0%EB%8A%A5%EA%B8%B0%ED%9A%8D%ED%9A%8C%EC%9D%98%EB%A1%9D.md) |
| E04 | [NHTSA Drowsy Driving (단독 운전자)](https://www.nhtsa.gov/risky-driving/drowsy-driving) |
| E05 | [NHTSA 동일 자료 (휴식·수면 권고)](https://www.nhtsa.gov/risky-driving/drowsy-driving) |
| E06 | [경찰청 정책브리핑 2024-04-05 (2019~23)](https://www.korea.kr/news/policyNewsView.do?newsId=148927915) |
| E07 | [Cai 외(2021) PMID 34461582, 체계적 고찰](https://pubmed.ncbi.nlm.nih.gov/34461582/) |
| E08 | [Abe(2023) PMID 37193281, PERCLOS 리뷰](https://pubmed.ncbi.nlm.nih.gov/37193281/) |
| E09 | [현대 GN7 2026 DAW 설명서](https://ownersmanual.hyundai.com/full_webhelp/GN7/2026/en_GN/idc8ee089f88a.html) |
| E10 | [Seeing Machines Guardian Gen3 FAQ p.10](https://seeingmachines.com/wp-content/uploads/2024/12/Guardian-Generation-3-Brochure-WEB.pdf#page=10) |
| E11 | [Google Gemini Live 도움말(Android)](https://support.google.com/gemini/answer/15274899?hl=en-gb) |
| E12 | [공공데이터포털 전국졸음쉼터(2026-03-05)](https://www.data.go.kr/data/15028203/standard.do) |
| E13 | [Streamlit st.camera_input](https://docs.streamlit.io/develop/api-reference/widgets/st.camera_input) |
| E14 | [Streamlit st.fragment](https://docs.streamlit.io/develop/api-reference/execution-flow/st.fragment) |
| E15 | [Google AI Edge Face Landmarker(Python)](https://developers.google.com/edge/mediapipe/solutions/vision/face_landmarker?tab=Python) |
| E16 | [OpenCV VideoCapture 4.x](https://docs.opencv.org/4.x/d8/dfe/classcv_1_1VideoCapture.html) |
| E17 | [FastAPI Request Body](https://fastapi.tiangolo.com/tutorial/body/) |
| E18 | [Streamlit st.audio_input](https://docs.streamlit.io/develop/api-reference/widgets/st.audio_input) |
| E19 | [MDN Autoplay guide](https://developer.mozilla.org/en-US/docs/Web/Media/Guides/Autoplay) |
| E20 | [Google Gemini 3.5 Flash-Lite 상세](https://aistudio.google.com/docs/models/gemini-3.5-flash-lite) |
| E21 | [Google GenerateContent 응답 스키마](https://aistudio.google.com/api-reference/generate-content) |
| E22 | [Google 토큰 안내](https://aistudio.google.com/docs/tokens) |
| E23 | [Google Rate limits](https://aistudio.google.com/docs/rate-limits) |
| E24 | [SQLite Transactions](https://www.sqlite.org/lang_transaction.html) (당시 비교 근거; 미채택) |
| E25 | [NHTSA Distracted Driving](https://www.nhtsa.gov/risky-driving/distracted-driving) |
| E26 | [Gemini API 추가 약관(효력 2026-03-23)](https://aistudio.google.com/docs/terms) |
| E27 | [Google Safety settings](https://aistudio.google.com/docs/safety-settings) |
| E28 | [Google Using API keys](https://aistudio.google.com/docs/api-key) |
| E29 | [FastAPI Testing](https://fastapi.tiangolo.com/tutorial/testing/) |
| E30 | [Google Models API](https://aistudio.google.com/api-reference/models) |
| E31 | [Google Gemini 3.5 Transcribe](https://aistudio.google.com/docs/models/gemini-3.5-transcribe) |
| E32 | [Google Gemini 3.8 Flash-Lite TTS](https://aistudio.google.com/docs/models/gemini-3.8-flash-lite-tts) |

E01~E03은 팀 회의 및 모의 시연. E04~E05 기존 NHTSA 문서. E06 정부 발표(기간 한정), E07/E08 PubMed 초록 및 DOI 확인: DOI 10.1016/j.smrv.2021.101533 / 10.1093/sleepadvances/zpad006. E09~E12 제조사/도움말·데이터 자원, E13~E32 공식 기술·안전 문서. 독립 성능·수요·실제 API 실행은 미검증.

### 강사 자료 및 전체 조사 기록

[PM 제작 프로세스(1~7단계, 8단계 제외)](https://yleeylee.notion.site/PM-2f72b0d658a6801e80d9ec80e9bf0f4d?pvs=25#2f72b0d658a6804b8458ffe1b75d7f3b)

[서비스기획의 시작과 끝, 사용자 이해하기](https://yleeylee.notion.site/2f72b0d658a6805a81b8e1c67f131111)

[AI 챗봇 화면구조 분석 — Gemini 사례](https://yleeylee.notion.site/AI-4432b0d658a680e7bdfadb14cc1a3358)

[승인된 기획 보완 조사 종합보고서: 출처별 지지·부정·미검증 및 후속 검증 계획](https://github.com/wallgot/one-touch/blob/3977a70373b9f672dd57b3db109110303fb3d321/docs_%EB%AC%B8%EC%84%9C/01-user-research_%EC%82%AC%EC%9A%A9%EC%9E%90%EB%A6%AC%EC%84%9C%EC%B9%98/planning-research-report_%EA%B8%B0%ED%9A%8D%EB%B3%B4%EC%99%84%EC%A1%B0%EC%82%AC%EC%A2%85%ED%95%A9%EB%B3%B4%EA%B3%A0%EC%84%9C.md)

공개 GitHub develop의 기준 커밋 3977a70. 2026.12.29 조사 결과 및 A안 제작 승인, 2026.12.30 제출 예정. 실제 제출 여부·기술 선택·제품 검증 결과는 별도 기록.

### 12/29 기술 결정 보완 (TECH-02)
- Supabase는 DBMS 확정이고 SDK/접속 방식·프로젝트/권한·DDL·실제 연결과 외부 서비스 배포는 미확정·미실행. 기존 E24(SQLite)의 비교 근거는 당시 검토 이력으로만 보존한다.
- [Supabase 공동 DB 준비 SDB01~04](supabase-setup_Supabase공동DB준비.md) (공식 자료·안전한 인수·검증), [동작감지 모델 비교 DM01~06](motion-detection-review_동작감지모델검토.md) (MediaPipe Face Landmarker + OpenCV 권고, 검증 전).

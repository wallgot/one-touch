# 웹캠 동작감지 모델 검토 및 사전 검증안

> 2026-12-29, 문서 조사. **우선 검증 권고: OpenCV VideoCapture + MediaPipe Face Landmarker + 시간 기반 판단 규칙.** 확정 아님. 실제 설치·추론·웹캠·성능·졸음 감지 효능 검증 미실시. F01/F02/F06/F15 확정 및 F03/F04 여유 후보 범위 유지. 운전자 상태를 의료적/안전한 운전 가능 여부로 진단하지 않는다.

## 1. 관찰 대상

F01 지속 영상 취득, F02 눈 개폐/깜빡임 및 감김 지속 관찰, F06 징후 기반 졸음 **의심** 이벤트, F15 최초 이후 지속/재발·재관찰. 하품 F03/고개 F04는 MVP에 넣지 않는다. 실제 졸음은 영상만으로 확정할 수 없다. 자연 깜빡임, 안경·조도·가림·얼굴 없음·장치 단절을 별도로 취급한다.

## 2. 후보 비교

| 후보 | 관찰 가능 신호 | 긍정 근거 | 부정/주의 | 2일 일정 판단 |
|---|---|---|---|---|
| MediaPipe Face Landmarker (DM01, DM02) | 얼굴 3D 특징점, blendshape·변환 행렬(선택); 눈 개폐·깜빡임 시간 규칙 및 여유 시 입/고개 | 기학습, 연속 프레임 지원, 눈 주변 상세 표현 | 졸음 자체 모델 아님; 임계값·조명/안경·각도·설치/모델 자산 검증 필요 | **1순위 검증** |
| OpenCV Haar Cascade (DM03) | 얼굴/눈 객체 영역 탐지 | 구현 접근 단순, CPU에서 짧은 비교 가능 | 눈 영역 미검출을 감김으로 간주하면 오탐. 세밀한 개폐 상태·시간 신뢰성 부족 | 기준선/차선 비교, F02 충족 확인 전 대체 불가 |
| MediaPipe Pose Landmarker (DM04) | 신체 자세·머리/어깨 위치 | 고개/신체 동작 확장 시 유용 | 눈꺼풀 개폐에 필요한 상세 특징 아님; 핵심 MVP 외 기능 | 후행/여유 시 비교 |
| YOLO Pose (DM05) | 사람 및 사전학습 COCO 관절(17개) | 전신/다인 장면 확장에 유리 | 눈 위치는 눈꺼풀 감김 분류 아님. 설치·추론/학습·라이선스 확인 비용 | 이번 MVP 미권고 |
| Teachable Machine 이미지 분류 / 직접 눈 상태 학습 (DM06) | 학습한 분류(열림/감김) | 수업식 이미지 모델 실험·비교 | 데이터 수집/개인정보·라이선스·분리 검증·배경 편향·시계열 규칙 필요. 실제 졸음 성능 보장 불가 | 자체 학습 후행 |

**OpenCV VideoCapture는 영상 취득 도구이지 졸음 감지 AI 모델이 아니다.** Face Landmarker도 얼굴 특징 추정 모델이며 졸음 의심 판단은 시간 기반 별도 정책. Streamlit WebRTC는 브라우저 영상 입력·전송 방식 후보이지 감지 모델이 아니다. 로컬 PC 우선, 원격 웹캠 전달 별도 검토.

## 3. 권고 구조(미확정)

```mermaid
flowchart LR
    C["OpenCV 웹캠 연속 취득"] --> M["MediaPipe Face Landmarker"]
    M --> O["눈 특징점/개폐 관찰값"]
    O --> T["시각·연속 감김/깜빡임 규칙"]
    T --> E["정상 관찰 / 의심 / 지속·재발 / 감지 불가"]
    E --> A["FastAPI 개입 정책"]
    A --> W["LLM과 독립한 기본 경고"]
    A --> L["이벤트 요약 → LLM/비식별 로그"]
```

- 발표 PC에서 로컬 처리, 단일 프로세스 카메라 소유 권장. 매 프레임 LLM/Supabase 호출 금지. 지속 관찰과 Streamlit 재실행 분리.
- Face Landmarker Tasks API, CPU 우선·공식 모델 자산, VIDEO 또는 LIVE_STREAM 후보. 단조 증가 프레임 시각, 누락/콜백 처리, 실제 SDK·모델 파일 해시/출처·라이선스 확인. EAR(눈 세로/가로 거리 비율) 및/또는 eye-blink blendshape 점수 비교. 개인 차이 때문에 임계값 숫자를 임의 확정하지 않는다. 연속 시간 기반, 미검출/중단은 정상이나 감김으로 해석하지 않는다.
- 신호 계약 후보: session_id, event_id, timestamp, observable, event_type, source, observation_summary. 감지→통합 담당; 영상 원본이나 식별 가능한 랜드마크 배열은 DB에 제공하지 않는다. 감지 불가/지속/재발·중복 제한·세션 종료/장치 해제 기준 합의.
- 미래 사용자별 적응/학습은 MVP 아님. 개인 보정값/규칙 적용을 모델 재학습으로 표현하지 않는다.

## 4. 12/31 감지 담당 사전 스모크(승인 후)

| 순서 | 입력/시험 | 기록할 수용 근거 |
|---|---|---|
| 1 | Windows 공통 venv, Python 3.12 후보, OpenCV/MediaPipe 설치·import, 공식 face_landmarker.task(버전/해시) | pip check, 호환 조합, 모델 출처/조건, 4 PC 재현 가능 |
| 2 | 실제 웹캠 연속 프레임·종료/재연결 | FPS·지연 실측, 누락/장치 사용 중/권한 오류; 사진 캡처 단독 아님 |
| 3 | 실내 평상 눈 개폐/자연 깜빡임 및 안전한 모의 지속 감김 | 시각·관찰값·판정 구간·오탐/미탐·개인 차이, 화면 증거는 원본 비공개 |
| 4 | 얼굴 벗어남, 안경/조명/가림·장치 단절·세션 종료 | 감지 불가 분리, 타임아웃/재개, 종료 뒤 늦은 이벤트 무시 |
| 5 | 합성 SC01~04(정상/의심/지속·재발/감지 불가) → 이벤트 샘플 → 통합 담당 | 계약 version, actual/mock 명시, 기본 경고 독립, 재현 절차 및 미해결 |

검증 **계획**. 모델 정확도·FPS·임계값·경고 지연 수용 기준은 PC 시험 후 팀 결정. 눈 감김은 안전한 실내 정지 상태에서 짧게 모의, 의도적 수면 박탈·실제 주행 시험 금지. 미감지는 안전 확인이 아니다. 설치/감지 실패 시 BLOCKED 및 합성 시험 범위 명시; 모의 이벤트를 실제 감지 성공이라고 보고하지 않는다.

## 5. 근거 ID와 출처 (조회 2026-12-29)

| ID | 출처 | 문서상 확인 결과 / 미검증 |
|---|---|---|
| DM01 | [Google MediaPipe Face Landmarker](https://developers.google.com/edge/mediapipe/solutions/vision/face_landmarker?tab=Python) | 연속 입력, 얼굴 특징점·blendshape·행렬; 자체 졸음 정확도 없음 |
| DM02 | [MediaPipe PyPI](https://pypi.org/project/mediapipe/) 및 [OpenCV VideoCapture](https://docs.opencv.org/4.x/d8/dfe/classcv_1_1VideoCapture.html) | Python 배포 및 카메라 캡처 문서; Windows SDK/모델 호환·라이선스 미검증 |
| DM03 | [OpenCV Cascade Classifier](https://docs.opencv.org/4.x/db/d28/tutorial_cascade_classifier.html) | 얼굴·눈 검출 예제; 감김 분류 및 졸음 효능 미검증 |
| DM04 | [MediaPipe Pose Landmarker](https://developers.google.com/edge/mediapipe/solutions/vision/pose_landmarker) | 자세 특징점, 눈꺼풀 모델 아님 |
| DM05 | [Ultralytics Pose](https://docs.ultralytics.com/tasks/pose/) | COCO 관절 모델; PC·눈 개폐·이용 조건 미검증 |
| DM06 | [Teachable Machine](https://teachablemachine.withgoogle.com/) | 이미지 분류 학습 도구; 데이터 권리, 성능·배포·실제 학습 미검증 |

[아키텍처](architecture_서비스기술구조.md) · [공동개발 착수](development-kickoff_공동개발착수계획.md) · [기존 조사 E15/E16](01-user-research_사용자리서치/planning-research-report_기획보완조사종합보고서.md). 기존 MVP 13건, R14~R17 일정/역할 불변.

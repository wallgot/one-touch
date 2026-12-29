# 기술스택 확정안 A 및 검증 기준 (TECH-03)

> **PL-14 (2026-12-29):** **MVP 총 17건 = 사용자 서비스 F번호 13건 + 운영·AI 품질관리 R14~R17 4건.** 모두 P0 필수 구현·QA. 원본 의견 46건(F01~F45+추가 의견 1건)은 역사적 모집단으로 그대로 유지하며, 6개 공통 요구사항과 M0~M9 필수 교육 평가 과제는 MVP 17건에 중복 합산하지 않는다. R14~R17 담당·협조 및 기존 일정의 변경은 없다.
2026-12-29 사용자 승인. 채택 결정과 실행 검증은 별개다. 현재 **배포 게이트 미통과**. MVP 17건(F 13 + R14~R17 4)·M0~M9·브랜드·역할·일정 유지. 다음 표의 버전은 검증 환경에서 실제 확인된 것만 고정값으로 기록하며 전체 의존성 잠금 파일은 아직 생성하지 않는다.

| ID | 채택안 | 검증 현황 |
|---|---|---|
| T01 | CPython 3.12.16 Windows x64 | 격리 환경 생성 통과 |
| T02 | VS Code / Git / uv 0.13.15 | uv 버전·격리 환경 생성 통과 |
| T03 | Streamlit | 과거 CI 1.69.0; 이번 설치 실패(DNS) |
| T04 | FastAPI + Uvicorn | 과거 CI 0.170.1 / 0.58.0; 이번 설치 실패 |
| T05 | OpenCV + MediaPipe Face Landmarker (로컬 모델) | 미설치·모델/장치 미검증 |
| T06 | EAR + 눈 감김 지속시간 규칙, 재평가 | 실제 영상·임계값·오탐/미탐 미검증 |
| T07 | Gemini API gemini-3.5-flash-lite / google-genai | 계정 모델 조회 및 실제 호출 미검증 |
| T08 | Streamlit st.audio_input WAV → Gemini 음성 입력/전사 및 응답 | 음성 권한·전사·실제 호출 미검증 |
| T09 | gemini-3.8-flash-lite-tts (v1beta) / winsound | winsound import 통과; 합성 및 실제 재생 미검증 |
| T10 | Supabase PostgreSQL / supabase SDK 2.x | 실DB·접속/권한/DDL 미검증 |
| T11 | SQL / pandas | 런타임 pandas 3.0.1, NumPy 2.3.5 합성 집계 통과; 격리 환경 설치 미검증 |
| T12 | Redis Cloud / redis-py / Redis Streams | 접속·XADD/XREAD 미검증 |
| T13 | Streamlit st.fragment + FastAPI 커서 조회 | 실제 UI·갱신 미검증 |
| T14 | pytest / GitHub Actions | 과거 초기 뼈대 CI 통과; 현재 재실행 미검증 |
| T15 | 로컬 Windows 실내 시연 | 실제 두 서버·4인 인수 미검증 |
| T16 | 외부 배포 필요 시 강사 확인, Render 운영 화면 예시 | 외부 배포 승인/실행 없음 |

## 구현 계약
- PC 웹캠은 FastAPI의 로컬 전용 작업 하나가 소유한다. 프런트는 상태 API를 조회하고 원본 영상은 저장·외부 전송하지 않는다. st.camera_input은 연속 감지로 쓰지 않는다. WebRTC 미채택. 눈 감김 판정은 설명 가능한 EAR/지속시간·보정 기준; 얼굴 미인지 및 카메라 오류는 감지 불가.
- F09 고정 경고는 LLM/TTS/DB 실패와 독립하고 TTS보다 우선. TTS 실제 실패 시 F20 미통과; 고정 WAV를 생성형 합성으로 표시 금지. 실내 또는 안전 정차 모의만, 실제 주행 검증/운전 지속 권고 금지.
- LLM 호출 목적 driver/ops_summary/tts 분리, 요청/실제 모델, 응답 및 지연, 공급자 반환 token usage 저장; 미제공 NULL, 0과 구별. R16의 사용자 페르소나 실험과 M6/M7 운영 요약 평가는 별개.
- FastAPI 서버만 Supabase/Redis/LLM 비밀값 접근; secret/service_role은 RLS 우회하므로 서버 접근 제한 및 API 권한 검사 필요. 합성 run_id 검증 데이터 사용, 원본/개인정보 저장 금지. DB가 원본이며 적재 성공 후 Redis Streams XADD(MAXLEN), A01 커서 XREAD API 조회/st.fragment 갱신. 실패 시 DB 조회 + 실시간 저하 표시, 폴링은 업무 통계 분모 제외.
- 정밀 API/DDL·권한·보존·페르소나 조건 및 M 담당 추가 배정은 미확정. 외부 서비스 비용/계정 사용 범위 별도 확인. 모델 접근 불가 시 임의 대체 금지, 팀장 승인 및 동일 조건 재검증 필요.

## 12/29 실행 기록 및 배포 게이트
- 새 격리 환경 생성 PASS, uv 실제 설치 명령 실행 결과 FAIL: PyPI DNS 조회 pypi.org 11001, exit 2. 전체 설치/uv pip check/격리 환경 통합 NOT RUN. 계정용 GEMINI_API_KEY/GOOGLE_API_KEY, SUPABASE_URL/KEY/SECRET_KEY, REDIS_URL 환경변수 이름 확인 결과 미설정. 실값 출력 없음.
- 과거 초기 뼈대 GitHub Actions PR #1 head 51e46eb (Python 3.12.10 x64)에서 초기 HTTP/UI 통과한 세 패키지 버전은 재현 시도 기준일 뿐 새 조합의 통과 버전 아님.
- 다음 순서: 인터넷 허용 환경에서 전체 설치 및 의존성 점검 → 모델 파일/카메라, 두 서버, Gemini 실제 텍스트·WAV·TTS, Supabase 합성 CRUD·권한, Redis Stream 유실/실패 fallback 및 로그/대시보드 관통 검증 → 승인된 실제 버전으로 uv lock 및 동결 → 검증 결과 사용자 확인 및 배포 승인 → 4인 동일 SHA 인수.
- 역할은 기존 확정 분담 그대로. 12/30 제출, 12/31 검증·환경 배포 승인 후 인수/설계만, 1/4~5 제품 개발·QA, 1/6 발표. 이번 작업은 GitHub 반영/배포/제품 기능 구현 아님.

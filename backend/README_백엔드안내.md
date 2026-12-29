# backend (백엔드)

FastAPI 필수. `main.py`는 현재 연결 확인용 `GET /health`만 제공한다. 실제 세션·감지·LLM·DB·관리자 API는 확정 MVP 범위에 한해 1/4–5 구현하며 제공한다고 가정하지 않는다.

프로젝트 루트에서 `python -m uvicorn backend.main:app --host 127.0.0.1 --port 8000` 실행. [설치/실행](../docs_문서/development-setup_개발환경설치안내.md) · [설계](../docs_문서/architecture_서비스기술구조.md).

DB 기술 확정: Supabase(PostgreSQL). FastAPI에서만 승인된 인증으로 접근하며 스키마·DB 연결·실제 로그/조회 구현은 아직 없다. [준비 절차](../docs_문서/supabase-setup_Supabase공동DB준비.md).

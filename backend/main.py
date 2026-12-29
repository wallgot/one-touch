"""공통 개발환경 연결 확인용. 제품 기능 또는 MVP 구현이 아니다."""
from fastapi import FastAPI

app = FastAPI(title="원터치 개발환경 연결 확인", version="0.1.0")


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok", "service": "one-touch-backend", "scope": "environment-check"}

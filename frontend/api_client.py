"""공통 개발환경과 백엔드 연결을 확인하는 HTTP 클라이언트."""
import json
import os
from urllib.error import HTTPError, URLError
from urllib.request import urlopen


def check_backend() -> tuple[bool, str]:
    base = os.getenv("API_BASE_URL", "http://127.0.0.1:8000").rstrip("/")
    try:
        with urlopen(f"{base}/health", timeout=3) as response:
            data = json.load(response)
        if isinstance(data, dict) and data.get("status") == "ok" and data.get("service") == "one-touch-backend":
            return True, "FastAPI 연결 성공"
        return False, "응답 형식이 예상과 다릅니다."
    except (HTTPError, URLError, TimeoutError, ValueError, OSError):
        return False, "FastAPI에 연결할 수 없습니다. 백엔드 실행 여부와 API_BASE_URL을 확인하세요."

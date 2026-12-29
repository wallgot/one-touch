"""실행 중인 두 서버의 연결 점검. 제품 기능 검증이 아님."""
from urllib.request import urlopen
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "frontend"))
from api_client import check_backend


def main() -> None:
    ok, message = check_backend()
    if not ok:
        raise RuntimeError(message)
    with urlopen("http://127.0.0.1:8501/", timeout=5) as response:
        if response.status != 200:
            raise RuntimeError(f"Streamlit HTTP {response.status}")
    print("PASS: FastAPI /health 및 Streamlit HTTP 접근")
    print("브라우저에서 연결 확인 버튼을 눌러 UI 실제 성공/실패 표시도 확인하세요.")

if __name__ == "__main__":
    main()

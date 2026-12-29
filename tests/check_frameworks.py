"""실제 FastAPI HTTP 서버와 Streamlit 컴포넌트 연결을 검증한다 (설치 후)."""
import os
import subprocess
import sys
import time
from pathlib import Path
from urllib.request import urlopen

from streamlit.testing.v1 import AppTest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "frontend"))
os.environ["API_BASE_URL"] = "http://127.0.0.1:8000"


def wait_url(url, process):
    deadline = time.monotonic() + 45
    while time.monotonic() < deadline:
        if process.poll() is not None:
            raise RuntimeError(f"Server stopped: {process.returncode}")
        try:
            with urlopen(url, timeout=1) as response:
                if response.status == 200:
                    return
        except OSError:
            time.sleep(0.5)
    raise RuntimeError(f"Timeout: {url}")


def stop(process):
    if process is None or process.poll() is not None:
        return
    process.terminate()
    try:
        process.wait(timeout=10)
    except subprocess.TimeoutExpired:
        process.kill()
        process.wait(timeout=10)


def main():
    # 독립 검증 환경에서 8000/8501 포트가 비어 있을 때만 실행한다.
    backend = subprocess.Popen([sys.executable, "-m", "uvicorn", "backend.main:app", "--host", "127.0.0.1", "--port", "8000"], cwd=ROOT)
    frontend = None
    try:
        wait_url("http://127.0.0.1:8000/health", backend)
        frontend = subprocess.Popen([sys.executable, "-m", "streamlit", "run", "frontend/app.py", "--server.address", "127.0.0.1", "--server.port", "8501", "--server.headless", "true", "--browser.gatherUsageStats", "false"], cwd=ROOT)
        wait_url("http://127.0.0.1:8501/", frontend)
        subprocess.run([sys.executable, "tests/smoke_http.py"], cwd=ROOT, check=True)
        app = AppTest.from_file(str(ROOT / "frontend/app.py")).run()
        assert not app.exception, app.exception
        app.button[0].click().run()
        assert app.success and not app.exception, "UI 성공 메시지 없음"
        stop(backend)
        app.button[0].click().run()
        assert app.error and not app.exception, "UI 오류 메시지 없음"
        print("PASS: FastAPI 및 Streamlit 실행, HTTP 연동, UI 성공/실패 표시")
    finally:
        stop(frontend)
        stop(backend)


if __name__ == "__main__":
    main()

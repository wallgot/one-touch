"""외부 의존성 없이 HTTP 연결 클라이언트 성공/실패 처리 검사."""
import json
import os
import sys
import unittest
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from threading import Thread
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "frontend"))
from api_client import check_backend


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        payload = json.dumps({"status": "ok", "service": "one-touch-backend"}).encode()
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.end_headers()
        self.wfile.write(payload)

    def log_message(self, *args):
        pass


class ClientTests(unittest.TestCase):
    def test_health_success(self):
        with ThreadingHTTPServer(("127.0.0.1", 0), Handler) as server:
            thread = Thread(target=server.serve_forever, daemon=True)
            thread.start()
            try:
                with patch.dict(os.environ, {"API_BASE_URL": f"http://127.0.0.1:{server.server_port}"}):
                    self.assertTrue(check_backend()[0])
            finally:
                server.shutdown()
                thread.join()

    def test_connection_failure(self):
        with patch("api_client.urlopen", side_effect=TimeoutError):
            self.assertFalse(check_backend()[0])

    def test_invalid_response(self):
        with patch("api_client.json.load", return_value={"status": "unexpected"}), patch("api_client.urlopen"):
            self.assertFalse(check_backend()[0])


if __name__ == "__main__":
    unittest.main()

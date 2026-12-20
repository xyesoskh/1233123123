from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlparse
import argparse

PAGE = Path(file).with_name("index.html")
class DemoHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        path = urlparse(self.path).path

        # /v/<id> — «фишинг-ссылка», отдаёт ту же заглушку
        if path == "/" or path == "/index.html" or path.startswith("/v/"):
            body = PAGE.read_bytes()
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(body)))
            self.send_header("Cache-Control", "no-store")
            self.send_header("Content-Security-Policy",
                             "default-src 'none'; style-src 'unsafe-inline'; "
                             "form-action 'none'; frame-ancestors 'none'; base-uri 'none'")
            self.end_headers()
            self.wfile.write(body)
            return

        # /preview.jpg — картинка для og:image
        if path == "/preview.jpg":
            img = Path(file).with_name("preview.jpg")
            if img.exists():
                body = img.read_bytes()
                self.send_response(200)
                self.send_header("Content-Type", "image/jpeg")
                self.send_header("Content-Length", str(len(body)))
                self.end_headers()
                self.wfile.write(body)
                return
            self.send_error(404)
            return

        self.send_error(404)

    def logmessage(self, *):
        pass


if name == "main":
    parser = argparse.ArgumentParser(description="Фишинг-ссылка: локальная демонстрация")
    parser.add_argument("--port", type=int, default=8765)
    args = parser.parse_args()
    with ThreadingHTTPServer(("127.0.0.1", args.port), DemoHandler) as server:
        print(f"Открой http://127.0.0.1:{server.server_port}/ . Остановка: Ctrl+C.",
              flush=True)
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            pass

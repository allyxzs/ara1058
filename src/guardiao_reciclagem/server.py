import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from .core import analyze, demo
from .web import page_html

PORT = 10580


def make_server(port=PORT):
    class H(BaseHTTPRequestHandler):
        def _send(self, code, body, ctype="application/json"):
            data = body.encode() if isinstance(body, str) else body
            self.send_response(code)
            self.send_header("Content-Type", ctype + "; charset=utf-8")
            self.send_header("Content-Length", str(len(data)))
            self.end_headers()
            self.wfile.write(data)

        def do_GET(self):
            if self.path == "/api/health":
                self._send(200, json.dumps({"ok": True, "agente": "ara1058", "porta": PORT}))
            elif self.path == "/api/demo":
                self._send(200, json.dumps(demo(), ensure_ascii=False))
            elif self.path in ("/", "/index.html"):
                self._send(200, page_html(), "text/html")
            else:
                self._send(404, json.dumps({"error": "not found"}))

        def do_POST(self):
            if self.path != "/api/analyze":
                return self._send(404, json.dumps({"error": "not found"}))
            try:
                n = int(self.headers.get("Content-Length", 0))
                payload = json.loads(self.rfile.read(n) or b"{}")
                batches = payload.get("batches", payload if isinstance(payload, list) else [])
                self._send(200, json.dumps(analyze(batches), ensure_ascii=False))
            except (ValueError, json.JSONDecodeError) as e:
                self._send(400, json.dumps({"error": str(e)}))

        def log_message(self, *a):
            pass

    return ThreadingHTTPServer(("127.0.0.1", port), H)


def serve(port=PORT):
    print(f"ARA 1058 Recycling Guardian at http://127.0.0.1:{port}")
    make_server(port).serve_forever()

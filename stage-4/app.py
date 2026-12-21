"""Tiny HTTP service that stores one shared counter.

Endpoints:
    GET /health                 -> 200 {"status":"ok"}
    GET /counter                -> 200 {"value":N}
    POST /counter/increment     -> 200 {"value":N+1}
    POST /_test/reset  {"value":N} -> 204, empty body (replaces value with N)

The counter starts at 0 when the service starts. All clients share one counter.
Bind 0.0.0.0; the listening port comes from PORT, defaulting to 8088.
"""

import json
import os
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

_counter = 0
_lock = threading.Lock()


def _json(handler, status, payload):
    body = json.dumps(payload).encode("utf-8")
    handler.send_response(status)
    handler.send_header("Content-Type", "application/json; charset=utf-8")
    handler.send_header("Content-Length", str(len(body)))
    handler.end_headers()
    handler.wfile.write(body)


class CounterHandler(BaseHTTPRequestHandler):
    server_version = "toy-counter/1.0"

    def log_message(self, _fmt, *_args):  # unused override args; renamed from format: builtin shadow
        return

    def _read_body(self):
        length = int(self.headers.get("Content-Length", 0))
        if length <= 0:
            return b""
        return self.rfile.read(length)

    def do_GET(self):
        if self.path == "/health":
            _json(self, 200, {"status": "ok"})
            return
        if self.path == "/counter":
            with _lock:
                value = _counter
            _json(self, 200, {"value": value})
            return
        if self.path == "/":
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.end_headers()
            with open("index.html", "rb") as f:
                self.wfile.write(f.read())
            return
        self.send_response(404)
        self.end_headers()

    def do_POST(self):
        global _counter
        if self.path == "/counter/increment":
            body = self._read_body()
            by = 1
            if body:
                try:
                    payload = json.loads(body.decode("utf-8"))
                except (ValueError, UnicodeDecodeError):
                    payload = None
                if isinstance(payload, dict):
                    by = payload.get("by", 1)
            with _lock:
                if isinstance(by, bool) or not isinstance(by, int) or by < 1:
                    self.send_response(400)
                    self.send_header("Content-Length", "0")
                    self.end_headers()
                    return
                _counter += by
                value = _counter
            _json(self, 200, {"value": value})
            return
        if self.path == "/_test/reset":
            body = self._read_body()
            value = None
            if body:
                try:
                    payload = json.loads(body.decode("utf-8"))
                except (ValueError, UnicodeDecodeError):
                    payload = None
                if isinstance(payload, dict) and isinstance(payload.get("value"), int):
                    value = payload["value"]
            if value is None:
                self.send_response(400)
                self.end_headers()
                return
            with _lock:
                _counter = value
            self.send_response(204)
            self.send_header("Content-Length", "0")
            self.end_headers()
            return
        self.send_response(404)
        self.end_headers()


def main():
    port = int(os.environ.get("PORT", "8088"))
    server = ThreadingHTTPServer(("0.0.0.0", port), CounterHandler)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        server.server_close()


if __name__ == "__main__":
    main()

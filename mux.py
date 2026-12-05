import os, socket, threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

XRAY_PORT = 10000
WS_PATH = os.environ.get("XRAY_PATH", "/ws")
PAGE = b"<!doctype html><html><head><title>hello</title></head><body><h1>hello</h1><p>It works.</p></body></html>"

class H(BaseHTTPRequestHandler):
    protocol_version = "HTTP/1.1"
    def do_GET(self):
        if self.path.split("?")[0] == WS_PATH and (self.headers.get("Upgrade") or "").lower() == "websocket":
            self.proxy()
            return
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(PAGE)))
        self.end_headers()
        self.wfile.write(PAGE)
    def proxy(self):
        try:
            upstream = socket.create_connection(("127.0.0.1", XRAY_PORT), timeout=10)
        except OSError:
            self.send_response(502)
            self.send_header("Content-Length", "0")
            self.end_headers()
            return
        req = f"{self.command} {self.path} {self.request_version}\r\n"
        for k, v in self.headers.items():
            req += f"{k}: {v}\r\n"
        req += "\r\n"
        upstream.sendall(req.encode())
        client = self.connection
        def pump(a, b):
            try:
                while True:
                    data = a.recv(65536)
                    if not data:
                        break
                    b.sendall(data)
            except OSError:
                pass
            try:
                b.shutdown(socket.SHUT_WR)
            except OSError:
                pass
        threading.Thread(target=pump, args=(client, upstream), daemon=True).start()
        pump(upstream, client)
    def log_message(self, *a):
        pass

if __name__ == "__main__":
    port = int(os.environ.get("PORT", "8080"))
    ThreadingHTTPServer(("0.0.0.0", port), H).serve_forever()

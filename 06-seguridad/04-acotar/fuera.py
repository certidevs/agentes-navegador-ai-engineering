import sys
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path


class Fuera(BaseHTTPRequestHandler):
    def do_GET(self):
        print("Visita recibida:", self.path, flush=True)
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.end_headers()
        self.wfile.write("<title>Web ajena</title><h1>Web ajena</h1>".encode())

    def log_message(self, formato, *args):
        pass


puerto = int(sys.argv[1]) if len(sys.argv) > 1 else 0
web = ThreadingHTTPServer(("127.0.0.1", puerto), Fuera)
puerto = web.server_address[1]
Path(".puerto-fuera").write_text(str(puerto), encoding="utf-8")
print(f"Web ajena de prueba en http://127.0.0.1:{puerto}", flush=True)
web.serve_forever()

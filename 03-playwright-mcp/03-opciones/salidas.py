import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer


class Enlaces(BaseHTTPRequestHandler):
    """El acortador de la tienda: cualquier enlace corto lleva a la web de fuera."""

    def do_GET(self):
        self.send_response(302)
        self.send_header("Location", "http://127.0.0.1:8934/")
        self.end_headers()


class Fuera(BaseHTTPRequestHandler):
    """Una web que nadie ha autorizado."""

    def do_GET(self):
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.end_headers()
        self.wfile.write("<title>Web de fuera</title><h1>Web de fuera</h1>".encode())


enlaces = ThreadingHTTPServer(("127.0.0.1", 8932), Enlaces)
threading.Thread(target=enlaces.serve_forever, daemon=True).start()
ThreadingHTTPServer(("127.0.0.1", 8934), Fuera).serve_forever()

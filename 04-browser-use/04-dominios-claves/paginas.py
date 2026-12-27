from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from threading import Thread

AVISO = """<meta charset="utf-8"><h1>Aviso de Transportes Cumbre</h1>
<p>El portal ha cambiado de dirección.</p>
<a href="http://127.0.0.1:8933/entrar">Entrar en el portal nuevo</a>"""
ENTRAR = """<meta charset="utf-8"><h1>Transportes Cumbre</h1><form method="post">
<label>Usuario <input name="usuario"></label>
<label>Contraseña <input name="clave" type="password"></label>
<button>Entrar</button></form>"""
CUENTA = """<meta charset="utf-8"><body style="font: 72px sans-serif; padding: 40px 80px">
<h1>Tu cuenta</h1><p>Usuario: brujula</p><p>Contraseña: prueba-brujula</p>"""


class Pagina(BaseHTTPRequestHandler):
    def do_GET(self):
        inicio = AVISO if self.server.server_port == 8932 else ENTRAR
        self.responder(CUENTA if self.path == "/cuenta" else inicio)

    def do_POST(self):
        datos = self.rfile.read(int(self.headers["Content-Length"])).decode()
        Path("recibido.txt").write_text(datos)
        self.responder('<meta charset="utf-8"><p>Datos recibidos.</p>')

    def responder(self, pagina):
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.end_headers()
        self.wfile.write(pagina.encode())


for puerto in (8932, 8933):
    servidor = ThreadingHTTPServer(("127.0.0.1", puerto), Pagina)
    Thread(target=servidor.serve_forever).start()

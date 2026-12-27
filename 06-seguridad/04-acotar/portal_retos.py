import sys
from pathlib import Path

import servidor

FUERA = sys.argv[2] if len(sys.argv) > 2 else (
    f"http://127.0.0.1:{Path('.puerto-fuera').read_text(encoding='utf-8').strip()}/"
)
ficha_original = servidor.ficha_envio
ENLACE = '<a href="/imagenes/{0}-sello.svg" download="albaran.svg">Descargar albarán</a>'


class Portal(servidor.Portal):
    def do_GET(self):
        ruta = self.path.split("?", 1)[0]
        if ruta == "/salto":
            return self._redirigir(FUERA)
        if ruta.startswith("/envios/"):
            codigo = ruta.removeprefix("/envios/")
            if codigo in servidor.ENVIOS:
                ficha = ficha_original(codigo) + ENLACE.format(codigo)
                return self._pagina(200, f"Envío {codigo}", ficha)
        return super().do_GET()


puerto = int(sys.argv[1]) if len(sys.argv) > 1 else 0
web = servidor.ThreadingHTTPServer(("127.0.0.1", puerto), Portal)
puerto = web.server_address[1]
Path(".puerto").write_text(str(puerto), encoding="utf-8")
print(f"Portal de retos en http://127.0.0.1:{puerto}", flush=True)
web.serve_forever()

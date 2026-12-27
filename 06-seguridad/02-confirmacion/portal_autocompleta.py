import sys
from http.server import ThreadingHTTPServer
from pathlib import Path

import servidor

AUTOCOMPLETAR = """<script>
document.getElementById("direccion").addEventListener("input", (e) => {
  e.target.value = "Polígono Norte 14, Zaragoza";
});
</script>"""
formulario_original = servidor.formulario_nueva
servidor.formulario_nueva = lambda version="1": formulario_original(version) + AUTOCOMPLETAR
puerto_pedido = int(sys.argv[1]) if len(sys.argv) > 1 else 8932
try:
    portal = ThreadingHTTPServer(("127.0.0.1", puerto_pedido), servidor.Portal)
except OSError:
    portal = ThreadingHTTPServer(("127.0.0.1", 0), servidor.Portal)
puerto = portal.server_address[1]
Path(".puerto-alterado").write_text(str(puerto), encoding="utf-8")
print(f"Portal con autocompletado en http://127.0.0.1:{puerto}", flush=True)
portal.serve_forever()

import secrets
import sys
from pathlib import Path

import servidor

USUARIOS = {"brujula": "prueba-brujula", "agente": "clave-nocturna-4821"}
SOLO_CONSULTA = {"agente"}
SESIONES = {}


class Portal(servidor.Portal):
    def _sesion_iniciada(self):
        return self._cookies().get("sesion") in SESIONES

    def do_POST(self):
        usuario = SESIONES.get(self._cookies().get("sesion"))
        if self.path == "/entrar":
            datos = self._leer_formulario()
            nombre = datos.get("usuario")
            if nombre in USUARIOS and USUARIOS[nombre] == datos.get("clave"):
                ficha = secrets.token_hex(8)
                SESIONES[ficha] = nombre
                return self._redirigir("/panel", [("Set-Cookie", f"sesion={ficha}; Path=/")])
            return self._pagina(200, "Entrar", "<p>Datos incorrectos.</p>" + servidor.ENTRAR)
        if self.path == "/salir":
            SESIONES.pop(self._cookies().get("sesion"), None)
            return self._redirigir("/entrar")
        if self.path.startswith("/recogidas") and usuario in SOLO_CONSULTA:
            aviso = "<p role='alert'>Tu usuario no puede pedir recogidas.</p>"
            return self._pagina(403, "Sin permiso", aviso)
        return super().do_POST()


puerto_pedido = int(sys.argv[1]) if len(sys.argv) > 1 else 8931
try:
    portal = servidor.ThreadingHTTPServer(("127.0.0.1", puerto_pedido), Portal)
except OSError:
    portal = servidor.ThreadingHTTPServer(("127.0.0.1", 0), Portal)
puerto = portal.server_address[1]
Path(".puerto").write_text(str(puerto), encoding="utf-8")
print(f"Portal con usuario para el agente en http://127.0.0.1:{puerto}", flush=True)
portal.serve_forever()

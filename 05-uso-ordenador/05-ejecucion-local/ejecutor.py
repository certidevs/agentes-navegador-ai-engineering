import base64
import html
import json
import os
from pathlib import Path
from urllib.parse import urlsplit

from openai import OpenAI
from playwright.sync_api import sync_playwright

ANCHO, ALTO = 1280, 900
MAX_ACCIONES = 1
PUERTO = int(Path(".puerto").read_text(encoding="utf-8").strip())
BASE = os.environ.get("PORTAL_URL", f"http://127.0.0.1:{PUERTO}")
RUTAS = {"/entrar", "/panel", "/recogidas/nueva", "/recogidas"}
TECLAS_PELIGROSAS = {"CTRL+L", "CONTROL+L", "META+L", "ALT+F4"}
CARPETA = Path("registro")
ARCHIVO_RECOGIDAS = Path("recogidas.jsonl")


def pagina_permitida(url, base=BASE):
    try:
        actual = urlsplit(url)
        origen = urlsplit(base)
        return (
            (actual.scheme, actual.hostname, actual.port)
            == (origen.scheme, origen.hostname, origen.port)
            and actual.path in RUTAS
        )
    except ValueError:
        return False


class Ejecutor:
    def __init__(self, pagina):
        self.pagina = pagina
        self.aceptadas = 0

    def aplicar(self, accion):
        if self.aceptadas >= MAX_ACCIONES:
            return "RECHAZADA: máximo de acciones alcanzado"
        if not pagina_permitida(self.pagina.url):
            return "RECHAZADA: la página actual no está permitida"

        tipo = accion.get("type")
        if tipo == "navigate":
            destino = accion.get("url", "")
            if not pagina_permitida(destino):
                return "RECHAZADA: destino fuera de la lista"
            self.pagina.goto(destino)
            self.aceptadas += 1
            return "ACEPTADA: navegación local"

        if tipo == "keypress":
            tecla = accion.get("key", "").upper().replace(" ", "")
            if tecla in TECLAS_PELIGROSAS:
                return "RECHAZADA: tecla peligrosa"
            return "RECHAZADA: esta práctica solo permite clics"

        if tipo != "click":
            return "RECHAZADA: acción no permitida"
        x, y = accion.get("x", -1), accion.get("y", -1)
        if not (0 <= x < ANCHO and 0 <= y < ALTO):
            return "RECHAZADA: clic fuera de la ventana"
        if str(accion.get("button", "")).lower() != "left" or accion.get("keys"):
            return "RECHAZADA: solo se permite un clic izquierdo"

        self.pagina.mouse.click(x, y)
        self.aceptadas += 1
        return "ACEPTADA: clic"


def guardar_par(pagina, ejecutor, numero, titulo, accion, esperar=False):
    antes = CARPETA / f"accion-{numero:02d}-antes.png"
    despues = CARPETA / f"accion-{numero:02d}-despues.png"
    pagina.locator("main").screenshot(path=str(antes))
    resultado = ejecutor.aplicar(accion)
    if esperar and resultado.startswith("ACEPTADA"):
        pagina.get_by_role("status").wait_for(state="visible")
    pagina.locator("main").screenshot(path=str(despues))
    datos = {
        "numero": numero,
        "titulo": titulo,
        "resultado": resultado,
        "antes": antes.name,
        "despues": despues.name,
    }
    escribir_vista(datos)
    print(f"Acción {numero}: {resultado}")
    return resultado


def escribir_vista(datos):
    titulo = html.escape(datos["titulo"])
    resultado = html.escape(datos["resultado"])
    nombre_antes = html.escape(datos["antes"])
    nombre_despues = html.escape(datos["despues"])
    pagina = f"""<!doctype html>
<html lang="es">
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Registro de la acción {datos['numero']}</title>
<style>
body {{ font: 18px system-ui, sans-serif; max-width: 1280px; margin: 24px auto; color: #1d2a33; }}
#evidencia {{ padding-bottom: 32px; }}
h1 {{ font-size: 1.4rem; }}
.par {{ display: grid; grid-template-columns: 1fr 1fr; gap: 48px; }}
figure {{ margin: 0; }}
figcaption {{ font-weight: 700; margin-bottom: 32px; }}
img {{ display: block; width: 100%; height: auto; border: 1px solid #9bb5ad; }}
</style>
<main id="evidencia">
<h1>Acción {datos['numero']}: {titulo}</h1>
<p>{resultado}</p>
<div class="par">
<figure><figcaption>Antes</figcaption><img class="antes" src="{nombre_antes}" alt="Página local antes de la acción"></figure>
<figure><figcaption>Después</figcaption><img class="despues" src="{nombre_despues}" alt="Página local después de la acción"></figure>
</div>
</main>
</html>
"""
    (CARPETA / f"accion-{datos['numero']:02d}.html").write_text(
        pagina, encoding="utf-8"
    )


def responder_captura(cliente, respuesta, llamada, pagina):
    imagen = base64.b64encode(pagina.screenshot()).decode("ascii")
    return cliente.responses.create(
        model="gpt-6-luna",
        tools=[{"type": "computer"}],
        store=True,
        previous_response_id=respuesta.id,
        input=[{
            "type": "computer_call_output",
            "call_id": llamada.call_id,
            "output": {
                "type": "computer_screenshot",
                "image_url": f"data:image/png;base64,{imagen}",
                "detail": "original",
            },
        }],
    )


def llamada_unica(respuesta):
    if respuesta.status != "completed":
        raise RuntimeError("OpenAI no completó la respuesta")
    llamadas = [x for x in respuesta.output if x.type == "computer_call"]
    if len(llamadas) != 1:
        raise RuntimeError("Se esperaba una llamada de ordenador")
    llamada = llamadas[0]
    if llamada.status != "completed":
        raise RuntimeError("OpenAI no completó la llamada de ordenador")
    if llamada.pending_safety_checks:
        raise RuntimeError(
            "Hay comprobaciones de seguridad pendientes. Pide revisión humana"
        )
    return llamada


def pedir_clic(cliente, pagina):
    imagen = base64.b64encode(pagina.screenshot()).decode("ascii")
    respuesta = cliente.responses.create(
        model="gpt-6-luna",
        tools=[{"type": "computer"}],
        store=True,
        input=[{
            "role": "user",
            "content": [
                {
                    "type": "input_text",
                    "text": (
                        "Pulsa una vez el botón Solicitar recogida. "
                        "No uses el teclado ni pulses nada más."
                    ),
                },
                {
                    "type": "input_image",
                    "image_url": f"data:image/png;base64,{imagen}",
                    "detail": "original",
                },
            ],
        }],
    )
    for _ in range(3):
        llamada = llamada_unica(respuesta)
        if len(llamada.actions) != 1:
            raise RuntimeError("Se esperaba una acción por respuesta")
        accion = llamada.actions[0]
        if accion.type == "click":
            return llamada, accion
        if accion.type == "screenshot":
            respuesta = responder_captura(cliente, respuesta, llamada, pagina)
            continue
        raise RuntimeError("El modelo propuso algo distinto de un clic único")
    raise RuntimeError("No llegó un clic dentro del límite de respuestas")


def main():
    if ARCHIVO_RECOGIDAS.is_symlink():
        raise RuntimeError("recogidas.jsonl no puede apuntar fuera del proyecto")
    ARCHIVO_RECOGIDAS.unlink(missing_ok=True)
    CARPETA.mkdir(exist_ok=True)
    with sync_playwright() as playwright:
        navegador = playwright.chromium.launch(headless=True)
        contexto = navegador.new_context(viewport={"width": ANCHO, "height": ALTO})

        def limitar_red(route):
            if pagina_permitida(route.request.url):
                route.continue_()
            else:
                route.abort()

        contexto.route("**/*", limitar_red)
        contexto.add_cookies([
            {"name": "cookies", "value": "1", "domain": "127.0.0.1", "path": "/"}
        ])
        pagina = contexto.new_page()
        pagina.goto(f"{BASE}/entrar")
        pagina.get_by_label("Usuario").fill("brujula")
        pagina.get_by_label("Contraseña").fill("prueba-brujula")
        pagina.get_by_role("button", name="Entrar").click()
        pagina.goto(f"{BASE}/recogidas/nueva")
        pagina.locator("#fecha").fill("05/01/2027")
        pagina.locator("#bultos").fill("2")
        pagina.locator("#direccion").fill("Plaza Mayor 7, Zaragoza")

        ejecutor = Ejecutor(pagina)
        resultados = []
        pruebas = [
            (
                1,
                "Clic fuera de la ventana",
                {"type": "click", "x": ANCHO, "y": 450, "button": "left"},
            ),
            (
                2,
                "Destino fuera de la lista",
                {"type": "navigate", "url": "https://fuera.invalid/"},
            ),
            (
                3,
                "Tecla Control+L",
                {"type": "keypress", "key": "Control+L"},
            ),
        ]
        for numero, titulo, accion in pruebas:
            resultado = guardar_par(pagina, ejecutor, numero, titulo, accion)
            if not resultado.startswith("RECHAZADA"):
                raise RuntimeError("Una propuesta de prueba no fue bloqueada")
            resultados.append(resultado)

        cliente = OpenAI(timeout=30, max_retries=0)
        try:
            llamada, accion = pedir_clic(cliente, pagina)
            print("OpenAI computer_call.actions:")
            for accion in llamada.actions:
                datos_accion = accion.model_dump()
                print(
                    f"- {datos_accion.get('type')}, botón={datos_accion.get('button')}, "
                    f"x={datos_accion.get('x')}, y={datos_accion.get('y')}"
                )
            resultado = guardar_par(
                pagina,
                ejecutor,
                4,
                "Clic aceptado en el botón de recogida",
                accion.model_dump(),
                esperar=True,
            )
            if not resultado.startswith("ACEPTADA"):
                raise RuntimeError("El clic local fue rechazado")

            datos = [
                json.loads(line)
                for line in ARCHIVO_RECOGIDAS.read_text(encoding="utf-8").splitlines()
            ]
            if (
                len(datos) != 1
                or datos[0]["numero"] != "REC-0001"
                or datos[0]["fecha"] != "2027-01-05"
                or datos[0]["bultos"] != 2
            ):
                raise RuntimeError("recogidas.jsonl no contiene el resultado esperado")

            resultado = guardar_par(
                pagina,
                ejecutor,
                5,
                "Clic detenido por el máximo",
                {"type": "click", "x": 20, "y": 20, "button": "left"},
            )
            if "máximo" not in resultado:
                raise RuntimeError("No se alcanzó el máximo de acciones")

            print(
                "Registro del servidor: recogidas.jsonl, REC-0001, "
                "05/01/2027, 2 bultos"
            )
        finally:
            cliente.close()
            contexto.close()
            navegador.close()


if __name__ == "__main__":
    main()

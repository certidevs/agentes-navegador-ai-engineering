import base64
import os
from urllib.parse import urlsplit

from openai import OpenAI
from playwright.sync_api import sync_playwright

BASE = os.environ.get("PORTAL_URL", "http://127.0.0.1:8931")
ORIGEN = urlsplit(BASE)
VENTANA = {"width": 1280, "height": 900}
TAREA = "Abre el detalle de BR-24077 con un clic izquierdo."


def limitar_red(route):
    destino = urlsplit(route.request.url)
    if (destino.scheme, destino.hostname, destino.port) == (
        "http", "127.0.0.1", ORIGEN.port
    ):
        route.continue_()
    else:
        route.abort()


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
            "Hay comprobaciones de seguridad pendientes. Pide revisión humana."
        )
    if len(llamada.actions) != 1:
        raise RuntimeError("Se esperaba una acción de ordenador")
    return llamada, llamada.actions[0]


def ejecutar():
    if not os.environ.get("OPENAI_API_KEY"):
        raise RuntimeError("Define OPENAI_API_KEY en el entorno")
    with sync_playwright() as playwright:
        navegador = playwright.chromium.launch(headless=True)
        contexto = navegador.new_context(viewport=VENTANA)
        contexto.route("**/*", limitar_red)
        pagina = contexto.new_page()
        cliente = OpenAI(timeout=30, max_retries=0)
        try:
            pagina.goto(f"{BASE}/envios/lista")
            pagina.get_by_role("button", name="Aceptar cookies").click()
            pagina.goto(f"{BASE}/envios/lista")
            png = pagina.screenshot()
            imagen = base64.b64encode(png).decode("ascii")
            respuesta = cliente.responses.create(
                model="gpt-6-luna",
                tools=[{"type": "computer"}],
                store=True,
                input=[{
                    "role": "user",
                    "content": [
                        {"type": "input_text", "text": TAREA},
                        {
                            "type": "input_image",
                            "image_url": f"data:image/png;base64,{imagen}",
                        },
                    ],
                }],
            )
            llamada, accion = llamada_unica(respuesta)
            if accion.type == "screenshot":
                respuesta = cliente.responses.create(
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
                llamada, accion = llamada_unica(respuesta)
            datos = accion.model_dump()
            x, y = datos.get("x", -1), datos.get("y", -1)
            if datos.get("type") != "click" or datos.get("button") != "left":
                raise RuntimeError("Solo se permite un clic izquierdo")
            if not (0 <= x < VENTANA["width"] and 0 <= y < VENTANA["height"]):
                raise RuntimeError("El clic queda fuera de la captura")
            pagina.mouse.click(x, y)
            pagina.wait_for_url(f"{BASE}/envios/BR-24077*")
            estado = pagina.locator("main").inner_text()
            if "Estado: En reparto" not in estado:
                raise RuntimeError("No aparece el estado esperado")
            print(f"Proveedor: OpenAI Responses, gpt-6-luna, clic ({x}, {y})")
            print(f"Ruta comprobada en el portal: {urlsplit(pagina.url).path}")
            print("Estado comprobado en el portal: En reparto")
        finally:
            cliente.close()
            contexto.close()
            navegador.close()


if __name__ == "__main__":
    ejecutar()

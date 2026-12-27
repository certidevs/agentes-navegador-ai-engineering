import base64
import os
from pathlib import Path
from urllib.parse import urlsplit

from openai import OpenAI
from playwright.sync_api import sync_playwright

PUERTO = Path(".puerto")
puerto = PUERTO.read_text().strip() if PUERTO.is_file() else "8931"
BASE = os.environ.get("PORTAL_URL", f"http://127.0.0.1:{puerto}")
PORT = urlsplit(BASE).port
VENTANA = {"width": 1280, "height": 900}
TAREA = "Abre una vez el detalle del envío BR-24077. Usa un clic izquierdo."


def solo_portal(route):
    destino = urlsplit(route.request.url)
    if destino.scheme == "http" and destino.hostname == "127.0.0.1":
        if destino.port == PORT:
            route.continue_()
            return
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
        print("Define OPENAI_API_KEY para enviar la captura a OpenAI.")
        return
    with sync_playwright() as playwright:
        navegador = playwright.chromium.launch(headless=True)
        contexto = navegador.new_context(viewport=VENTANA)
        contexto.route("**/*", solo_portal)
        pagina = contexto.new_page()
        try:
            pagina.goto(f"{BASE}/envios/lista")
            pagina.get_by_role("button", name="Aceptar cookies").click()
            pagina.goto(f"{BASE}/envios/lista")
            png = pagina.screenshot()
            imagen = base64.b64encode(png).decode("ascii")
            cliente = OpenAI()
            respuesta = cliente.responses.create(
                model="gpt-6-luna",
                tools=[{"type": "computer"}],
                store=True,
                input=[
                    {
                        "role": "user",
                        "content": [
                            {"type": "input_text", "text": TAREA},
                            {
                                "type": "input_image",
                                "image_url": f"data:image/png;base64,{imagen}",
                            },
                        ],
                    }
                ],
            )
            llamada, accion = llamada_unica(respuesta)
            if accion.type == "screenshot":
                respuesta = cliente.responses.create(
                    model="gpt-6-luna",
                    tools=[{"type": "computer"}],
                    store=True,
                    previous_response_id=respuesta.id,
                    input=[
                        {
                            "type": "computer_call_output",
                            "call_id": llamada.call_id,
                            "output": {
                                "type": "computer_screenshot",
                                "image_url": f"data:image/png;base64,{imagen}",
                                "detail": "original",
                            },
                        }
                    ],
                )
                llamada, accion = llamada_unica(respuesta)
            accion = accion.model_dump()
            x, y = accion.get("x", -1), accion.get("y", -1)
            if accion.get("type") != "click" or accion.get("button") != "left":
                raise RuntimeError("Solo se permite un clic izquierdo")
            if not (0 <= x < 1280 and 0 <= y < 900):
                raise RuntimeError("El clic queda fuera de la ventana")
            pagina.mouse.click(x, y)
            pagina.wait_for_url(f"{BASE}/envios/BR-24077*")
            resultado = pagina.locator("main").inner_text()
            if "Estado: En reparto" not in resultado:
                raise RuntimeError("La ficha no confirma el estado esperado")
            print(f"Clic izquierdo solicitado por el modelo: ({x}, {y})")
            print("Resultado comprobado en el portal: Estado: En reparto")
        finally:
            contexto.close()
            navegador.close()
if __name__ == "__main__":
    ejecutar()

import base64
import os
from pathlib import Path
from urllib.parse import urlsplit

from openai import OpenAI
from playwright.sync_api import sync_playwright

PUERTO = Path(".puerto")
puerto = PUERTO.read_text().strip() if PUERTO.is_file() else "8931"
BASE = os.environ.get("PORTAL_URL", f"http://127.0.0.1:{puerto}")
ORIGEN = urlsplit(BASE)
VENTANA = {"width": 1280, "height": 900}
PASOS = [
    ("abre BR-24077", "/envios/BR-24077", "Estado: En reparto"),
    ("vuelve al listado", "/envios/lista", "Envíos de la tienda"),
    ("abre BR-24102", "/envios/BR-24102", "Estado: En tránsito, centro de Zaragoza"),
    ("vuelve al listado", "/envios/lista", "Envíos de la tienda"),
]
MAX_VUELTAS = 4
MAX_PETICIONES = 12
ESPERADOS = [(ruta, texto) for _, ruta, texto in PASOS[:MAX_VUELTAS]]
acciones = ", ".join(descripcion for descripcion, _, _ in PASOS[:MAX_VUELTAS])
TAREA = (
    f"Completa estos {len(ESPERADOS)} pasos en orden, con exactamente un clic por respuesta: "
    f"{acciones}. Después de cada captura de resultado, continúa con el paso siguiente. "
    f"Termina cuando hayas completado el paso {len(ESPERADOS)}."
)


def limitar_red(route):
    destino = urlsplit(route.request.url)
    mismo_origen = (
        destino.scheme == "http"
        and destino.hostname == "127.0.0.1"
        and destino.port == ORIGEN.port
    )
    if mismo_origen:
        route.continue_()
    else:
        route.abort()


def devolver_captura(cliente, respuesta, llamada, png):
    imagen = base64.b64encode(png).decode("ascii")
    return cliente.responses.create(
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


def mostrar_uso(respuesta):
    uso = respuesta.usage
    if uso is None:
        return
    detalle = getattr(uso, "input_tokens_details", None)
    tokens_imagen = getattr(detalle, "image_tokens", None)
    texto_imagen = tokens_imagen if tokens_imagen is not None else "no separado"
    print(
        f"Uso de esta petición: entrada={uso.input_tokens}, "
        f"imagen={texto_imagen} tokens, salida={uso.output_tokens}"
    )


def llamada_unica(respuesta):
    if respuesta.status != "completed":
        raise RuntimeError("OpenAI no completó la respuesta")
    llamadas = [x for x in respuesta.output if x.type == "computer_call"]
    if len(llamadas) != 1:
        raise RuntimeError("La respuesta no trae una única llamada de ordenador")
    llamada = llamadas[0]
    if llamada.status != "completed":
        raise RuntimeError("OpenAI no completó la llamada de ordenador")
    if llamada.pending_safety_checks:
        raise RuntimeError(
            "Hay comprobaciones de seguridad pendientes. Pide revisión humana."
        )
    if len(llamada.actions) != 1:
        raise RuntimeError("El ejemplo admite una acción por respuesta")
    return llamada, llamada.actions[0]


def ejecutar():
    if not os.environ.get("OPENAI_API_KEY"):
        raise RuntimeError("Define OPENAI_API_KEY en el entorno de la terminal")
    with sync_playwright() as playwright:
        navegador = playwright.chromium.launch(headless=True)
        contexto = navegador.new_context(viewport=VENTANA)
        contexto.route("**/*", limitar_red)
        pagina = contexto.new_page()
        try:
            pagina.goto(f"{BASE}/envios/lista")
            pagina.get_by_role("button", name="Aceptar cookies").click()
            pagina.goto(f"{BASE}/envios/lista")
            imagen = base64.b64encode(pagina.screenshot()).decode("ascii")
            cliente = OpenAI(timeout=30, max_retries=0)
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
                                "detail": "original",
                            },
                        ],
                    }
                ],
            )
            vueltas = 0
            for peticion in range(1, MAX_PETICIONES + 1):
                mostrar_uso(respuesta)
                llamada, accion = llamada_unica(respuesta)
                if accion.type == "screenshot":
                    respuesta = devolver_captura(
                        cliente, respuesta, llamada, pagina.screenshot()
                    )
                    continue
                if accion.type != "click":
                    raise RuntimeError("Solo se permite un clic o una captura")

                accion = accion.model_dump()
                x, y = accion.get("x", -1), accion.get("y", -1)
                if accion.get("button") != "left" or accion.get("keys"):
                    raise RuntimeError(
                        "Solo se permite un clic izquierdo sin modificadores"
                    )
                if not (0 <= x < VENTANA["width"] and 0 <= y < VENTANA["height"]):
                    raise RuntimeError("La coordenada queda fuera de la captura enviada")
                pagina.mouse.click(x, y)
                ruta, texto = ESPERADOS[vueltas]
                pagina.wait_for_url(f"{BASE}{ruta}*")
                if texto not in pagina.locator("main").inner_text():
                    raise RuntimeError("La página no muestra el resultado esperado")
                vueltas += 1
                print(f"Vuelta {vueltas}: clic ({x}, {y}), {ruta}, resultado comprobado")
                png = pagina.screenshot()
                if vueltas == len(ESPERADOS):
                    break
                respuesta = devolver_captura(cliente, respuesta, llamada, png)
            if vueltas != len(ESPERADOS):
                raise RuntimeError(
                    f"Se alcanzó el límite antes de completar {len(ESPERADOS)} vueltas"
                )
        finally:
            contexto.close()
            navegador.close()


if __name__ == "__main__":
    ejecutar()

"""El esqueleto del bucle de uso del ordenador, sin navegador ni modelo.

Las lecciones escriben el bucle dentro del script. Aquí está separado en tres
piezas que tú inyectas: `pedir` (lo que le mandas al modelo), `aplicar` (lo que
hace tu navegador con la acción) y `comprobar` (lo que dice si el resultado era
el esperado). Así se prueba el bucle entero con respuestas escritas a mano, sin
gastar saldo, y en tu proyecto solo cambias las tres piezas.

    uv run python 05-uso-ordenador/plantillas/bucle_ordenador.py
"""

from __future__ import annotations

from dataclasses import dataclass, field


@dataclass
class Respuesta:
    """Lo que el modelo devolvió en una vuelta: una acción o una captura."""

    tipo: str
    x: int = -1
    y: int = -1
    boton: str = "left"
    teclas: list[str] = field(default_factory=list)


@dataclass
class Resultado:
    """Una vuelta del bucle, tal como queda para el informe."""

    vuelta: int
    tipo: str
    texto: str


def pedir_captura(tarea: str, png: bytes) -> dict:
    """La petición con la primera imagen, para abrir el bucle."""
    import base64

    imagen = base64.b64encode(png).decode("ascii")
    return {
        "model": "gpt-6-luna",
        "tools": [{"type": "computer"}],
        "store": True,
        "input": [{
            "role": "user",
            "content": [
                {"type": "input_text", "text": tarea},
                {"type": "input_image",
                 "image_url": f"data:image/png;base64,{imagen}", "detail": "original"},
            ],
        }],
    }


def pedir_resultado(id_anterior: str, llamada: str, png: bytes) -> dict:
    """La siguiente vuelta, colgando de la anterior y con la captura nueva."""
    import base64

    imagen = base64.b64encode(png).decode("ascii")
    return {
        "model": "gpt-6-luna",
        "tools": [{"type": "computer"}],
        "store": True,
        "previous_response_id": id_anterior,
        "input": [{
            "type": "computer_call_output",
            "call_id": llamada,
            "output": {
                "type": "computer_screenshot",
                "image_url": f"data:image/png;base64,{imagen}",
                "detail": "original",
            },
        }],
    }


def dentro(ventana: dict, x: int, y: int) -> bool:
    """Si la coordenada cae dentro de la captura que se mandó."""
    return 0 <= x < ventana["width"] and 0 <= y < ventana["height"]


def revisa(respuesta: Respuesta, ventana: dict) -> str:
    """Si esa acción se puede ejecutar, o por qué no."""
    if respuesta.tipo == "screenshot":
        return "captura"
    if respuesta.tipo != "click":
        return f"acción no permitida: {respuesta.tipo}"
    if respuesta.boton != "left" or respuesta.teclas:
        return "solo se permite un clic izquierdo sin modificadores"
    if not dentro(ventana, respuesta.x, respuesta.y):
        return "la coordenada queda fuera de la captura enviada"
    return "clic"


def bucle(pedir, aplicar, comprobar, esperados: list[tuple[str, str]],
          ventana: dict, limite: int = 12) -> list[Resultado]:
    """Da vueltas hasta completar `esperados` o hasta agotar `limite`.

    `pedir` recibe la petición y devuelve una `Respuesta`; `aplicar` recibe la
    `Respuesta` y devuelve el texto de la página; `comprobar` recibe ese texto y
    la ruta esperada y devuelve si vale.
    """
    hechas: list[Resultado] = []
    id_anterior = ""
    paso = 0
    for vuelta in range(1, limite + 1):
        respuesta = pedir(id_anterior)
        veredicto = revisa(respuesta, ventana)
        if veredicto != "clic":
            # Una captura o una acción que no pasa la revisión: no cuenta como paso.
            id_anterior = aplicar(respuesta) or id_anterior
            tipo = "captura" if veredicto == "captura" else "rechazada"
            hechas.append(Resultado(vuelta, tipo, veredicto))
            continue
        id_anterior = aplicar(respuesta) or id_anterior
        ruta, texto = esperados[paso]
        if not comprobar(ruta, texto):
            raise RuntimeError(f"La página no muestra el resultado esperado en {ruta}")
        paso += 1
        hechas.append(Resultado(vuelta, "clic", f"{ruta}, {texto}"))
        if paso >= len(esperados):
            return hechas
    raise RuntimeError(f"Se alcanzó el límite antes de completar {len(esperados)} vueltas")


def ejemplo() -> list[Resultado]:
    """Cuatro vueltas contra páginas escritas a mano, sin navegador."""
    paginas = {
        "/envios/BR-24077": "Estado: En reparto",
        "/envios/lista": "Envíos de la tienda",
        "/envios/BR-24102": "Estado: En tránsito",
    }
    guion = [Respuesta("screenshot"), Respuesta("click", 300, 200),
             Respuesta("click", 300, 240), Respuesta("click", 300, 200),
             Respuesta("click", 300, 240)]
    estado = {"vuelta": 0, "id": "r0"}

    def pedir(id_anterior):
        respuesta = guion[estado["vuelta"]]
        estado["vuelta"] += 1
        estado["id"] = f"r{estado['vuelta']}"
        return respuesta

    def aplicar(respuesta):
        return estado["id"]

    def comprobar(ruta, texto):
        return texto if paginas.get(ruta, "").startswith(texto) else ""

    return bucle(pedir, aplicar, comprobar,
                 [("/envios/BR-24077", "Estado: En reparto"),
                  ("/envios/lista", "Envíos de la tienda"),
                  ("/envios/BR-24102", "Estado: En tránsito")],
                 {"width": 1280, "height": 900})


if __name__ == "__main__":
    for vuelta in ejemplo():
        print(f"Vuelta {vuelta.vuelta}: {vuelta.tipo}, {vuelta.texto}")

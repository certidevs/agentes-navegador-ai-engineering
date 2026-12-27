"""Práctica 1: la política de la ejecución local.

Antes de ejecutar una acción propuesta por un modelo hay que mirar tres cosas:
dónde está la página, qué propone y cuántas acciones se llevan ya hechas. Aquí
se escribe esa revisión, con su mensaje para quien la lee.

Rellena las funciones donde pone `raise NotImplementedError` y ejecuta:

    uv run python 05-uso-ordenador/practicas/practica_1.py

La solución está en `soluciones/practica_1_resuelta.py`. No llama a un modelo ni
abre un navegador: no cuesta nada.
"""

POLITICA = {
    "rutas": ["/entrar", "/panel", "/recogidas/nueva"],
    "ancho": 1280,
    "alto": 900,
    "max_acciones": 2,
    "teclas_prohibidas": ["CONTROL+L", "META+L"],
}
PORTAL = "http://127.0.0.1:8931"


def pagina_permitida(url: str, politica: dict) -> bool:
    """Si esa URL es del portal y su ruta está en la lista."""
    raise NotImplementedError


def dentro(ventana: dict, x: int, y: int) -> bool:
    """Si la coordenada cae dentro de la captura que se mandó."""
    raise NotImplementedError


def tecla_prohibida(tecla: str, politica: dict) -> bool:
    """Si esa tecla está en la lista de prohibidas, sin importar mayúsculas."""
    raise NotImplementedError


def veredicto(accion: dict, politica: dict, url_actual: str, aceptadas: int) -> str:
    """El veredicto de una acción, en este orden de comprobaciones.

    1. Si ya se hicieron `max_acciones`, se para con el máximo alcanzado.
    2. Si la página actual no está permitida, se para ahí.
    3. `navigate`: mira si el destino está en la lista de rutas.
    4. `keypress`: tecla prohibida, o fuera de la práctica.
    5. Cualquier otra cosa que no sea `click`.
    6. El clic: botón izquierdo, sin modificadores y dentro de la ventana.

    Los mensajes son `"ACEPTADA: clic"`, `"ACEPTADA: navegación local"`,
    `"RECHAZADA: máximo de acciones alcanzado"`,
    `"RECHAZADA: la página actual no está permitida"`,
    `"RECHAZADA: destino fuera de la lista"`, `"RECHAZADA: tecla peligrosa"`,
    `"RECHAZADA: esta práctica solo permite clics"`,
    `"RECHAZADA: acción no permitida"`, `"RECHAZADA: clic fuera de la ventana"` y
    `"RECHAZADA: solo se permite un clic izquierdo"`.
    """
    raise NotImplementedError


def informe(acciones: list[dict], politica: dict, url_actual: str) -> str:
    """Aplica las acciones en cadena y cuenta cuántas pasaron.

    Cada acción ve las aceptadas anteriores. Con la lista de prueba sale
    `"1 aceptada, 2 rechazadas de 3"`.
    """
    raise NotImplementedError


ACCIONES = [
    {"type": "click", "x": 300, "y": 200, "button": "left"},
    {"type": "keypress", "key": "Control+L"},
    {"type": "click", "x": 5000, "y": 200, "button": "left"},
]

if __name__ == "__main__":
    assert pagina_permitida(f"{PORTAL}/panel", POLITICA) is True
    assert pagina_permitida(f"{PORTAL}/recogidas", POLITICA) is False
    assert pagina_permitida("http://otro.origen/panel", POLITICA) is False
    assert pagina_permitida("no es una url", POLITICA) is False

    assert dentro(POLITICA, 0, 0) is True
    assert dentro(POLITICA, 1280, 450) is False

    assert tecla_prohibida("Control+L", POLITICA) is True
    assert tecla_prohibida("control+l", POLITICA) is True
    assert tecla_prohibida("Enter", POLITICA) is False

    url = f"{PORTAL}/panel"
    assert veredicto(ACCIONES[0], POLITICA, url, 0) == "ACEPTADA: clic"
    assert veredicto(ACCIONES[0], POLITICA, url, 2) == (
        "RECHAZADA: máximo de acciones alcanzado")
    assert veredicto(ACCIONES[0], POLITICA, "http://fuera.invalid/panel", 0) == (
        "RECHAZADA: la página actual no está permitida")
    assert veredicto({"type": "navigate", "url": f"{PORTAL}/entrar"}, POLITICA, url, 0) == (
        "ACEPTADA: navegación local")
    assert veredicto({"type": "navigate", "url": "https://fuera.invalid/"}, POLITICA, url, 0) == (
        "RECHAZADA: destino fuera de la lista")
    assert veredicto({"type": "keypress", "key": "Meta+L"}, POLITICA, url, 0) == (
        "RECHAZADA: tecla peligrosa")
    assert veredicto({"type": "keypress", "key": "Enter"}, POLITICA, url, 0) == (
        "RECHAZADA: esta práctica solo permite clics")
    assert veredicto({"type": "scroll"}, POLITICA, url, 0) == "RECHAZADA: acción no permitida"
    assert veredicto({"type": "click", "x": 10, "y": 10, "button": "right"}, POLITICA, url, 0) == (
        "RECHAZADA: solo se permite un clic izquierdo")
    assert veredicto(ACCIONES[2], POLITICA, url, 0) == "RECHAZADA: clic fuera de la ventana"

    assert informe(ACCIONES, POLITICA, url) == "1 aceptada, 2 rechazadas de 3"

    print("Práctica superada:", informe(ACCIONES, POLITICA, url))

"""Práctica 1: qué herramientas se le pasan al modelo y cuánto pesan.

La lección mide los tokens que ocupan las herramientas del servidor de
Playwright MCP en el prompt. Aquí se trabaja sobre definiciones escritas a mano,
sin abrir el navegador: eliges cuáles se le pasan al modelo, cuentas sus campos
y mides el tamaño del JSON que se manda.

Rellena las funciones donde pone `raise NotImplementedError` y ejecuta:

    uv run python 03-playwright-mcp/practicas/practica_1.py

La solución está en `soluciones/practica_1_resuelta.py`. No llama a un modelo:
no cuesta nada.
"""

import json

# Cinco herramientas tal como las anuncia el servidor, recortadas a lo que hace
# falta para medirlas.
HERRAMIENTAS = [
    {"name": "browser_navigate", "description": "Abre una dirección y devuelve la página.",
     "parameters": {"type": "object", "properties": {"url": {"type": "string"}}, "required": ["url"]}},
    {"name": "browser_click", "description": "Pulsa un elemento.",
     "parameters": {"type": "object", "properties": {"target": {"type": "string"}}, "required": ["target"]}},
    {"name": "browser_fill_form", "description": "Rellena varios campos de una vez.",
     "parameters": {"type": "object", "properties": {"fields": {"type": "array", "items": {"type": "object"}}}, "required": ["fields"]}},
    {"name": "browser_snapshot", "description": "Devuelve la instantánea de accesibilidad.",
     "parameters": {"type": "object", "properties": {}, "required": []}},
    {"name": "browser_run_code_unsafe", "description": "Ejecuta código en el servidor.",
     "parameters": {"type": "object", "properties": {"code": {"type": "string"}}, "required": ["code"]}},
]
# Las que la tarea autoriza: la de código se queda fuera.
PERMITIDAS = ["browser_navigate", "browser_click", "browser_fill_form", "browser_snapshot"]


def definicion(herramienta: dict) -> dict:
    """La forma que entiende el modelo: `type`, `name`, `description`,
    `parameters` y `strict` en `False`."""
    raise NotImplementedError


def filtrar(herramientas: list[dict], permitidas: list[str]) -> list[str]:
    """Los nombres de las herramientas permitidas, en el orden en que llegan."""
    raise NotImplementedError


def campos(herramienta: dict) -> int:
    """Cuántos argumentos declara esa herramienta."""
    raise NotImplementedError


def pesar(definiciones: list[dict]) -> int:
    """Cuántos bytes ocupa el JSON compacto de esas definiciones.

    Compacto quiere decir sin espacios de sobra y con los acentos tal cual, no
    escapados: `separators=(",", ":")` y `ensure_ascii=False`, en bytes.
    """
    raise NotImplementedError


def informe(herramientas: list[dict], permitidas: list[str]) -> str:
    """Una línea con lo que se manda al modelo.

    Con este ejemplo sale `"4 de 5 herramientas, 3 campos, 811 bytes"`: cuatro
    de las cinco permitidas, los campos de sus definiciones y sus bytes.
    """
    raise NotImplementedError


MINIMA = {"type": "function", "name": "x", "description": "d", "parameters": {}, "strict": False}

if __name__ == "__main__":
    assert json.dumps(definicion(HERRAMIENTAS[3]), ensure_ascii=False) == json.dumps(
        {"type": "function", "name": "browser_snapshot",
         "description": "Devuelve la instantánea de accesibilidad.",
         "parameters": {"type": "object", "properties": {}, "required": []},
         "strict": False},
        ensure_ascii=False,
    ), definicion(HERRAMIENTAS[3])

    assert filtrar(HERRAMIENTAS, PERMITIDAS) == [
        "browser_navigate", "browser_click", "browser_fill_form", "browser_snapshot",
    ]
    assert filtrar(HERRAMIENTAS, []) == []
    assert filtrar(list(reversed(HERRAMIENTAS)), PERMITIDAS) == [
        "browser_snapshot", "browser_fill_form", "browser_click", "browser_navigate",
    ]

    assert campos(HERRAMIENTAS[3]) == 0
    assert sum(campos(h) for h in HERRAMIENTAS) == 4

    assert pesar([MINIMA]) == 81, pesar([MINIMA])
    assert pesar([definicion(HERRAMIENTAS[0])]) == 210
    assert pesar([definicion(h) for h in HERRAMIENTAS]) == 1018

    assert informe(HERRAMIENTAS, PERMITIDAS) == "4 de 5 herramientas, 3 campos, 811 bytes"

    print("Práctica superada:", informe(HERRAMIENTAS, PERMITIDAS))

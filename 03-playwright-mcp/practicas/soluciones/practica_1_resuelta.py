"""Solución de la práctica 1: qué herramientas se le pasan al modelo.

    uv run python 03-playwright-mcp/practicas/soluciones/practica_1_resuelta.py
"""

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from practica_1 import HERRAMIENTAS, PERMITIDAS, campos, definicion, filtrar, informe, pesar  # noqa: E402


def definicion(herramienta):
    return {
        "type": "function",
        "name": herramienta["name"],
        "description": herramienta["description"],
        "parameters": herramienta["parameters"],
        "strict": False,
    }


def filtrar(herramientas, permitidas):
    return [h["name"] for h in herramientas if h["name"] in permitidas]


def campos(herramienta):
    return len(herramienta["parameters"].get("properties", {}))


def pesar(definiciones):
    texto = json.dumps(definiciones, ensure_ascii=False, separators=(",", ":"))
    return len(texto.encode("utf-8"))


def informe(herramientas, permitidas):
    elegidas = filtrar(herramientas, permitidas)
    total = sum(campos(h) for h in herramientas if h["name"] in elegidas)
    bytes_ = pesar([definicion(h) for h in herramientas if h["name"] in elegidas])
    return f"{len(elegidas)} de {len(herramientas)} herramientas, {total} campos, {bytes_} bytes"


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

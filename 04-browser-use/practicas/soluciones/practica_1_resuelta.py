"""Solución de la práctica 1: qué envíos no tienen recogida todavía.

    uv run python 04-browser-use/practicas/soluciones/practica_1_resuelta.py
"""

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from practica_1 import (  # noqa: E402
    ENVIOS,
    REGISTRO,
    estado,
    filas,
    informe,
    pendientes,
    recogidas_de,
)


def filas(registro):
    return [json.loads(linea) for linea in registro.splitlines() if linea.strip()]


def recogidas_de(registro, envio):
    return [f for f in filas(registro) if f"envío {envio}" in f["direccion"]]


def pendientes(registro, envios, cuantos):
    return [e for e in envios if not recogidas_de(registro, e)][:cuantos]


def estado(registro, envio):
    textos = [f"{f['numero']} para el {f['fecha']}" for f in recogidas_de(registro, envio)]
    return " y ".join(textos) or "SIN RECOGIDA"


def informe(registro, envios, cuantos):
    elegidos = pendientes(registro, envios, cuantos)
    return f"{len(elegidos)} de {len(envios)} pendientes: " + ", ".join(elegidos)


if __name__ == "__main__":
    assert len(filas(REGISTRO)) == 2
    assert filas("") == []

    assert len(recogidas_de(REGISTRO, "BR-24077")) == 1
    assert recogidas_de(REGISTRO, "BR-24130") == []
    assert recogidas_de(REGISTRO, "BR-24077")[0]["numero"] == "REC-0001"

    assert pendientes(REGISTRO, ENVIOS, 3) == ["BR-24011", "BR-24102", "BR-24130"]
    assert pendientes(REGISTRO, ENVIOS, 10) == ["BR-24011", "BR-24102", "BR-24130"]
    assert pendientes(REGISTRO, ENVIOS, 0) == []

    assert estado(REGISTRO, "BR-24118") == "REC-0002 para el 2026-01-06"
    assert estado(REGISTRO, "BR-24011") == "SIN RECOGIDA"

    assert informe(REGISTRO, ENVIOS, 2) == "2 de 5 pendientes: BR-24011, BR-24102"

    print("Práctica superada:", informe(REGISTRO, ENVIOS, 2))

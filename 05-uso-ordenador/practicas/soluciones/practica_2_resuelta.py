"""Solución de la práctica 2: el peso y el coste de cada vuelta del bucle.

    uv run python 05-uso-ordenador/practicas/soluciones/practica_2_resuelta.py
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from practica_2 import (  # noqa: E402
    TARIFA,
    VUELTAS,
    dolares,
    informe,
    parte_imagen,
    por_dia,
    por_recorrido,
    texto,
)


def texto(uso):
    return uso["entrada"] - uso["imagen"]


def dolares(uso):
    entrada, lectura, escritura, salida = TARIFA
    return (texto(uso) * entrada + uso["salida"] * salida) / 1_000_000


def por_recorrido(vueltas):
    return sum(dolares(uso) for uso in vueltas)


def parte_imagen(vueltas):
    total = sum(uso["entrada"] for uso in vueltas)
    if total == 0:
        return 0.0
    return sum(uso["imagen"] for uso in vueltas) / total


def por_dia(vueltas, recorridos):
    return round(por_recorrido(vueltas) * recorridos, 6)


def informe(vueltas, recorridos):
    return (
        f"{len(vueltas)} vueltas, {parte_imagen(vueltas):.0%} de imagen, "
        f"{por_recorrido(vueltas):.6f} USD, {por_dia(vueltas, recorridos):.6f} USD al día"
    )


if __name__ == "__main__":
    assert texto(VUELTAS[0]) == 300
    assert texto({"entrada": 1000, "imagen": 1000, "salida": 0}) == 0

    assert dolares(VUELTAS[0]) == 0.00005, dolares(VUELTAS[0])
    assert dolares({"entrada": 1_000_000, "imagen": 0, "salida": 0}) == 0.10
    assert round(dolares({"entrada": 0, "imagen": 0, "salida": 1_000_000}), 6) == 0.50

    assert round(por_recorrido(VUELTAS), 6) == 0.00041, por_recorrido(VUELTAS)
    assert por_recorrido([]) == 0.0

    assert round(parte_imagen(VUELTAS), 2) == 0.48
    assert parte_imagen([{"entrada": 10, "imagen": 0, "salida": 0}]) == 0.0

    assert por_dia(VUELTAS, 200) == 0.082, por_dia(VUELTAS, 200)

    assert informe(VUELTAS, 200) == (
        "3 vueltas, 48% de imagen, 0.000410 USD, 0.082000 USD al día"
    )

    print("Práctica superada:", informe(VUELTAS, 200))

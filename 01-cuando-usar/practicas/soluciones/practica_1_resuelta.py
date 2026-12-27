"""Solución de la práctica 1: validar lo que el portal guardó.

    uv run python 01-cuando-usar/practicas/soluciones/practica_1_resuelta.py
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from practica_1 import (  # noqa: E402
    BULTOS_ESPERADOS,
    DIRECCION_ESPERADA,
    FECHA_ESPERADA,
    REGISTROS,
    es_valida,
    informe,
    motivos,
    registros,
    resumen,
)


def motivos(registro):
    fallos = []
    if registro.get("fecha") != FECHA_ESPERADA:
        fallos.append("fecha")
    if registro.get("bultos") != BULTOS_ESPERADOS:
        fallos.append("bultos")
    if registro.get("direccion") != DIRECCION_ESPERADA:
        fallos.append("direccion")
    return fallos


def es_valida(registro):
    return not motivos(registro)


def resumen(datos):
    validas = sum(1 for registro in datos if es_valida(registro))
    return {"total": len(datos), "validas": validas, "invalidas": len(datos) - validas}


def informe(datos):
    if not datos:
        return "sin registros"
    cuentas = resumen(datos)
    return (
        f"{cuentas['total']} registros, {cuentas['validas']} válidos, "
        f"{cuentas['invalidas']} con fallo"
    )


if __name__ == "__main__":
    datos = registros(REGISTROS)
    assert len(datos) == 5

    assert motivos({"fecha": FECHA_ESPERADA, "bultos": 1, "direccion": DIRECCION_ESPERADA}) == ["bultos"]
    assert motivos({"bultos": BULTOS_ESPERADOS}) == ["fecha", "direccion"]
    assert motivos({"fecha": "2026-02-02", "bultos": 9, "direccion": "Otra calle"}) == [
        "fecha", "bultos", "direccion"
    ]
    assert motivos(datos[0]) == []

    assert es_valida(datos[0]) is True
    assert es_valida(datos[1]) is False
    assert es_valida(datos[3]) is False

    assert resumen(datos) == {"total": 5, "validas": 2, "invalidas": 3}
    assert informe(datos) == "5 registros, 2 válidos, 3 con fallo"
    assert informe([]) == "sin registros"

    print("Práctica superada:", informe(datos))

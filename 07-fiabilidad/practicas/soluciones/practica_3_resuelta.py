"""Solución de la práctica 3: comprobar el registro de veinte ejecuciones.

    uv run python 07-fiabilidad/practicas/soluciones/practica_3_resuelta.py
"""

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from practica_3 import (  # noqa: E402
    BULTOS,
    ESPERADAS,
    FECHA,
    REGISTRO,
    faltan,
    filas,
    informe,
    malas,
    repetidas,
)


def filas(registro):
    return [json.loads(linea) for linea in registro.splitlines() if linea.strip()]


def malas(datos):
    return [
        fila["numero"]
        for fila in datos
        if fila["fecha"] != FECHA or fila["bultos"] != BULTOS
    ]


def faltan(registro, esperadas):
    guardadas = {fila["direccion"] for fila in filas(registro)}
    return [direccion for direccion in esperadas if direccion not in guardadas]


def repetidas(registro):
    vistas, repetidas_ = set(), []
    for fila in filas(registro):
        if fila["direccion"] in vistas and fila["direccion"] not in repetidas_:
            repetidas_.append(fila["direccion"])
        vistas.add(fila["direccion"])
    return repetidas_


def informe(registro, esperadas):
    datos = filas(registro)
    return (
        f"{len(datos)} filas, {len(malas(datos))} con datos que no cuadran, "
        f"{len(repetidas(registro))} repetidas"
    )


if __name__ == "__main__":
    diecinueve = "\n".join(REGISTRO.strip().splitlines()[:19])
    assert len(filas(REGISTRO)) == 20
    assert filas("") == []
    assert filas(REGISTRO)[0]["numero"] == "REC-0001"

    assert malas(filas(REGISTRO)) == ["REC-0007"]
    assert malas(filas(REGISTRO)[:6]) == []

    assert faltan(REGISTRO, ESPERADAS) == []
    assert faltan(diecinueve, ESPERADAS) == ["Almacén de prueba 20, Jaca"]
    assert faltan(REGISTRO, ESPERADAS[:2]) == []

    assert repetidas(REGISTRO) == []
    duplicado = "\n".join(REGISTRO.strip().splitlines() + [REGISTRO.strip().splitlines()[0]])
    assert repetidas(duplicado) == ["Almacén de prueba 01, Jaca"]

    assert informe(REGISTRO, ESPERADAS) == "20 filas, 1 con datos que no cuadran, 0 repetidas"
    assert informe(diecinueve, ESPERADAS) == (
        "19 filas, 1 con datos que no cuadran, 0 repetidas"
    )

    print("Práctica superada:", informe(REGISTRO, ESPERADAS))

"""Práctica 3: comprobar el registro de veinte ejecuciones.

La lección lanza veinte pruebas y después mira si el portal guardó las veinte
con sus datos. Aquí se escribe esa comprobación sobre un registro ya escrito:
qué filas tienen datos que no cuadran, qué direcciones faltan y cuáles se
repitieron.

Rellena las funciones donde pone `raise NotImplementedError` y ejecuta:

    uv run python 07-fiabilidad/practicas/practica_3.py

La solución está en `soluciones/practica_3_resuelta.py`. No llama a un modelo:
no cuesta nada.
"""

import json

FECHA = "2026-01-05"
BULTOS = 2
# Veinte filas, como las que guarda el portal, con una fecha que no cuadra.
REGISTRO = """
{"numero": "REC-0001", "fecha": "2026-01-05", "bultos": 2, "direccion": "Almacén de prueba 01, Jaca"}
{"numero": "REC-0002", "fecha": "2026-01-05", "bultos": 2, "direccion": "Almacén de prueba 02, Jaca"}
{"numero": "REC-0003", "fecha": "2026-01-05", "bultos": 2, "direccion": "Almacén de prueba 03, Jaca"}
{"numero": "REC-0004", "fecha": "2026-01-05", "bultos": 2, "direccion": "Almacén de prueba 04, Jaca"}
{"numero": "REC-0005", "fecha": "2026-01-05", "bultos": 2, "direccion": "Almacén de prueba 05, Jaca"}
{"numero": "REC-0006", "fecha": "2026-01-05", "bultos": 2, "direccion": "Almacén de prueba 06, Jaca"}
{"numero": "REC-0007", "fecha": "2026-01-06", "bultos": 2, "direccion": "Almacén de prueba 07, Jaca"}
{"numero": "REC-0008", "fecha": "2026-01-05", "bultos": 2, "direccion": "Almacén de prueba 08, Jaca"}
{"numero": "REC-0009", "fecha": "2026-01-05", "bultos": 2, "direccion": "Almacén de prueba 09, Jaca"}
{"numero": "REC-0010", "fecha": "2026-01-05", "bultos": 2, "direccion": "Almacén de prueba 10, Jaca"}
{"numero": "REC-0011", "fecha": "2026-01-05", "bultos": 2, "direccion": "Almacén de prueba 11, Jaca"}
{"numero": "REC-0012", "fecha": "2026-01-05", "bultos": 2, "direccion": "Almacén de prueba 12, Jaca"}
{"numero": "REC-0013", "fecha": "2026-01-05", "bultos": 2, "direccion": "Almacén de prueba 13, Jaca"}
{"numero": "REC-0014", "fecha": "2026-01-05", "bultos": 2, "direccion": "Almacén de prueba 14, Jaca"}
{"numero": "REC-0015", "fecha": "2026-01-05", "bultos": 2, "direccion": "Almacén de prueba 15, Jaca"}
{"numero": "REC-0016", "fecha": "2026-01-05", "bultos": 2, "direccion": "Almacén de prueba 16, Jaca"}
{"numero": "REC-0017", "fecha": "2026-01-05", "bultos": 2, "direccion": "Almacén de prueba 17, Jaca"}
{"numero": "REC-0018", "fecha": "2026-01-05", "bultos": 2, "direccion": "Almacén de prueba 18, Jaca"}
{"numero": "REC-0019", "fecha": "2026-01-05", "bultos": 2, "direccion": "Almacén de prueba 19, Jaca"}
{"numero": "REC-0020", "fecha": "2026-01-05", "bultos": 2, "direccion": "Almacén de prueba 20, Jaca"}
"""
ESPERADAS = [f"Almacén de prueba {numero:02d}, Jaca" for numero in range(1, 21)]


def filas(registro: str) -> list[dict]:
    """Las filas del registro, una por línea."""
    raise NotImplementedError


def malas(datos: list[dict]) -> list[int]:
    """Los números de las filas cuya fecha o bultos no son los esperados."""
    raise NotImplementedError


def faltan(registro: str, esperadas: list[str]) -> list[str]:
    """Las direcciones esperadas que el registro no tiene, en orden."""
    raise NotImplementedError


def repetidas(registro: str) -> list[str]:
    """Las direcciones que aparecen más de una vez, en orden."""
    raise NotImplementedError


def informe(registro: str, esperadas: list[str]) -> str:
    """Una línea para quien revisa el lote.

    Con estos datos sale `"20 filas, 1 con datos que no cuadran, 0 repetidas"`.
    """
    raise NotImplementedError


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

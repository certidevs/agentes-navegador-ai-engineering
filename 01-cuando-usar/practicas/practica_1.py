"""Práctica 1: validar lo que el portal guardó.

La lección comprueba una recogida con una condición larga dentro de un `any`.
Aquí lo conviertes en funciones que se pueden reutilizar y que dicen *por qué*
una recogida no vale, no solo si vale.

Trabajas con las líneas de un `recogidas.jsonl` que están al principio del
fichero. Rellena las funciones donde pone `raise NotImplementedError` y ejecuta:

    uv run python 01-cuando-usar/practicas/practica_1.py

Cuando pasen las comprobaciones de abajo, la práctica está hecha. La solución
está en `soluciones/practica_1_resuelta.py`.
"""

import json

# Lo que Marta pedía en cada alta de esta tanda.
FECHA_ESPERADA = "2026-01-05"
BULTOS_ESPERADOS = 2
DIRECCION_ESPERADA = "Calle Mayor 12, Jaca"

REGISTROS = """
{"fecha": "2026-01-05", "bultos": 2, "direccion": "Calle Mayor 12, Jaca", "codigo": "REC-0001"}
{"fecha": "2026-01-05", "bultos": 3, "direccion": "Calle Mayor 12, Jaca", "codigo": "REC-0002"}
{"fecha": "2026-01-06", "bultos": 2, "direccion": "Calle Mayor 12, Jaca", "codigo": "REC-0003"}
{"fecha": "2026-01-05", "bultos": 2, "direccion": "Calle Mayor 1", "codigo": "REC-0004"}
{"fecha": "2026-01-05", "bultos": 2, "direccion": "Calle Mayor 12, Jaca", "codigo": "REC-0005"}
"""


def registros(texto: str) -> list[dict]:
    """Las líneas de texto como diccionarios. Este paso ya está hecho."""
    return [json.loads(linea) for linea in texto.strip().splitlines()]


def motivos(registro: dict) -> list[str]:
    """Qué campos del `registro` no son los que se pidieron.

    Devuelve una lista vacía si está todo bien. Los motivos son textos cortos:
    `"fecha"`, `"bultos"`, `"direccion"`, según qué campo falle. Un campo que no
    existe en el registro también cuenta como motivo.
    """
    raise NotImplementedError


def es_valida(registro: dict) -> bool:
    """Si el registro cumple las tres condiciones. Usa `motivos`."""
    raise NotImplementedError


def resumen(registros: list[dict]) -> dict:
    """Un dict con tres cuentas: `total`, `validas` e `invalidas`."""
    raise NotImplementedError


def informe(registros: list[dict]) -> str:
    """Una línea con el recuento, por ejemplo: `5 registros, 3 válidos, 2 con fallo`.

    Si no hay ningún registro, devuelve `sin registros`.
    """
    raise NotImplementedError


if __name__ == "__main__":
    datos = registros(REGISTROS)
    assert len(datos) == 5, "Deberían ser cinco líneas"

    assert motivos({"fecha": FECHA_ESPERADA, "bultos": 1, "direccion": DIRECCION_ESPERADA}) == ["bultos"]
    assert motivos({"bultos": BULTOS_ESPERADOS}) == ["fecha", "direccion"]
    assert motivos({
        "fecha": "2026-02-02", "bultos": 9, "direccion": "Otra calle"
    }) == ["fecha", "bultos", "direccion"]
    assert motivos(datos[0]) == [], "El primero está bien"

    assert es_valida(datos[0]) is True
    assert es_valida(datos[1]) is False
    assert es_valida(datos[3]) is False

    cuentas = resumen(datos)
    assert cuentas == {"total": 5, "validas": 2, "invalidas": 3}, cuentas

    assert informe(datos) == "5 registros, 2 válidos, 3 con fallo"
    assert informe([]) == "sin registros"

    print("Práctica superada:", informe(datos))
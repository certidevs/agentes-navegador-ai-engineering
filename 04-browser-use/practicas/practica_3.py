"""Práctica 3: comparar lo que dijo el agente con lo que guardó el portal.

La lección devuelve una salida con tipo y la compara a mano con el registro.
Aquí se escribe esa comparación: diez ejecuciones, una de ellas con la
referencia vacía, y un informe que dice cuáles fallan y por qué.

Rellena las funciones donde pone `raise NotImplementedError` y ejecuta:

    uv run python 04-browser-use/practicas/practica_3.py

La solución está en `soluciones/practica_3_resuelta.py`. No llama a un modelo:
no cuesta nada.
"""

# Diez ejecuciones: lo que el agente dijo que había hecho.
DICHAS = [
    {"numero": 1, "referencia": "REC-0001", "fecha": "2026-01-05"},
    {"numero": 2, "referencia": "REC-0002", "fecha": "2026-01-05"},
    {"numero": 3, "referencia": "REC-0003", "fecha": "2026-01-05"},
    {"numero": 4, "referencia": "REC-0004", "fecha": "2026-01-05"},
    {"numero": 5, "referencia": "REC-0005", "fecha": "2026-01-05"},
    {"numero": 6, "referencia": "REC-0006", "fecha": "2026-01-05"},
    {"numero": 7, "referencia": None, "fecha": None},
    {"numero": 8, "referencia": "REC-0008", "fecha": "2026-01-05"},
    {"numero": 9, "referencia": "REC-0009", "fecha": "2026-01-05"},
    {"numero": 10, "referencia": "REC-0010", "fecha": "2026-01-06"},
]
# Lo que el portal guardó de verdad, una fila por ejecución.
SERVIDOR = """{"numero": "REC-0001", "fecha": "2026-01-05"}
{"numero": "REC-0002", "fecha": "2026-01-05"}
{"numero": "REC-0003", "fecha": "2026-01-05"}
{"numero": "REC-0004", "fecha": "2026-01-05"}
{"numero": "REC-0005", "fecha": "2026-01-05"}
{"numero": "REC-0006", "fecha": "2026-01-05"}
{"numero": "REC-0008", "fecha": "2026-01-05"}
{"numero": "REC-0009", "fecha": "2026-01-05"}"""


def filas(servidor: str) -> list[dict]:
    """Las filas que el portal guardó, una por línea."""
    raise NotImplementedError


def buscar(filas_guardadas: list[dict], referencia: str | None) -> dict | None:
    """La fila de esa referencia, o `None` si el portal no guardó nada."""
    raise NotImplementedError


def coincide(dicha: dict, servidor: str) -> bool:
    """Si lo que dijo el agente es lo que el portal guardó para esa ejecución."""
    raise NotImplementedError


def fallan(dichas: list[dict], servidor: str) -> list[int]:
    """Los números de las ejecuciones que no coinciden, en orden."""
    raise NotImplementedError


def informe(dichas: list[dict], servidor: str) -> str:
    """Una línea para el que revisa el lote.

    Con estos datos sale `"8 de 10 coinciden; fallan 7, 10"`.
    """
    raise NotImplementedError


if __name__ == "__main__":
    assert len(filas(SERVIDOR)) == 8
    assert filas("") == []

    assert buscar(filas(SERVIDOR), "REC-0003") == {"numero": "REC-0003",
                                                   "fecha": "2026-01-05"}
    assert buscar(filas(SERVIDOR), None) is None
    assert buscar(filas(SERVIDOR), "REC-9999") is None

    assert coincide(DICHAS[0], SERVIDOR) is True
    assert coincide(DICHAS[6], SERVIDOR) is False
    assert coincide(DICHAS[9], SERVIDOR) is False

    assert fallan(DICHAS, SERVIDOR) == [7, 10]
    assert fallan(DICHAS[:1], SERVIDOR) == []

    assert informe(DICHAS, SERVIDOR) == "8 de 10 coinciden; fallan 7, 10"

    print("Práctica superada:", informe(DICHAS, SERVIDOR))

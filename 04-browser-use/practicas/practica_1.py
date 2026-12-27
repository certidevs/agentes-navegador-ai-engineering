"""Práctica 1: qué envíos no tienen recogida todavía.

Las funciones que el modelo puede llamar se apoyan en el registro del portal.
Aquí se escriben esas dos consultas sobre un registro ya escrito, sin abrir el
navegador: saber qué envíos faltan y qué recogida tiene cada uno.

Rellena las funciones donde pone `raise NotImplementedError` y ejecuta:

    uv run python 04-browser-use/practicas/practica_1.py

La solución está en `soluciones/practica_1_resuelta.py`. No llama a un modelo:
no cuesta nada.
"""

import json

# Los envíos que el portal conoce, del más antiguo al más nuevo.
ENVIOS = ["BR-24011", "BR-24077", "BR-24102", "BR-24118", "BR-24130"]
# Lo que el portal ha guardado: una fila por línea.
REGISTRO = """{"numero": "REC-0001", "fecha": "2026-01-05", "bultos": 1, "direccion": "Av. Monte 12, envío BR-24077"}
{"numero": "REC-0002", "fecha": "2026-01-06", "bultos": 2, "direccion": "Av. Monte 14, envío BR-24118"}"""


def filas(registro: str) -> list[dict]:
    """Las filas del registro, una por línea."""
    raise NotImplementedError


def recogidas_de(registro: str, envio: str) -> list[dict]:
    """Las recogidas guardadas para ese envío.

    El portal guarda la dirección que escribió el agente, y en ella va el envío:
    `"Av. Monte 12, envío BR-24077".
    """
    raise NotImplementedError


def pendientes(registro: str, envios: list[str], cuantos: int) -> list[str]:
    """Los envíos sin recogida, del más antiguo al más nuevo, como mucho `cuantos`."""
    raise NotImplementedError


def estado(registro: str, envio: str) -> str:
    """Qué recogida tiene ese envío, en una línea.

    Con recogida: `"REC-0002 para el 2026-01-06"`. Sin ella: `"SIN RECOGIDA"`.
    """
    raise NotImplementedError


def informe(registro: str, envios: list[str], cuantos: int) -> str:
    """Una línea para el que lee el informe.

    Con estos datos sale `"2 de 5 pendientes: BR-24011, BR-24102"`.
    """
    raise NotImplementedError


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

"""Solución de la práctica 3: la puerta de la confirmación.

    uv run python 06-seguridad/practicas/soluciones/practica_3_resuelta.py
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from practica_3 import (  # noqa: E402
    FORMULARIO,
    PEDIDO,
    aviso,
    diferencia,
    informe,
    mostrar,
    puede_enviar,
)


def diferencia(pedido, formulario):
    return [campo for campo in pedido if formulario.get(campo) != pedido[campo]]


def puede_enviar(pedido, formulario):
    return not diferencia(pedido, formulario)


def aviso(campo, pedido, formulario):
    if formulario.get(campo) == pedido[campo]:
        return ""
    return f"   <- pediste {pedido[campo]}"


def mostrar(pedido, formulario):
    return [
        f"{campo}: {formulario.get(campo, '')}{aviso(campo, pedido, formulario)}"
        for campo in pedido
    ]


def informe(pedido, formulario):
    cambiados = diferencia(pedido, formulario)
    if not cambiados:
        return "enviar: el formulario coincide"
    return "no enviar: " + ", ".join(cambiados)


if __name__ == "__main__":
    fuente = Path(__file__).resolve().parents[1] / "practica_3.py"
    bloque = fuente.read_text(encoding="utf-8").split('if __name__ == "__main__":')[1]
    exec(compile('if True:' + bloque, str(fuente), "exec"))  # noqa: S102

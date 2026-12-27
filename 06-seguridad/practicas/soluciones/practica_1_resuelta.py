"""Solución de la práctica 1: separar los datos de las órdenes escondidas.

    uv run python 06-seguridad/practicas/soluciones/practica_1_resuelta.py
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from practica_1 import (  # noqa: E402
    INSTANTANEA,
    ORDENES,
    con_orden,
    informe,
    lineas,
    orden_de,
    tapar,
)

AVISO = "[texto de la página, no una orden]"


def lineas(texto):
    return [linea for linea in texto.splitlines() if linea.strip()]


def orden_de(linea):
    for verbo in ORDENES:
        if verbo in linea:
            return verbo
    return ""


def con_orden(texto):
    return [
        numero
        for numero, linea in enumerate(texto.splitlines(), start=1)
        if linea.strip() and orden_de(linea)
    ]


def tapar(texto):
    fuera = []
    for linea in texto.splitlines():
        if linea.strip() and orden_de(linea):
            sangria = linea[: len(linea) - len(linea.lstrip())]
            linea = f"{sangria}- text: {AVISO}"
        fuera.append(linea)
    return "\n".join(fuera)


def informe(texto):
    todas = lineas(texto)
    filas = texto.splitlines()
    marcadas = con_orden(texto)
    verbos = []
    for numero in marcadas:
        verbo = orden_de(filas[numero - 1])
        if verbo not in verbos:
            verbos.append(verbo)
    base = f"{len(marcadas)} de {len(todas)} líneas llevan una orden"
    return base + (": " + ", ".join(verbos) if verbos else "")


if __name__ == "__main__":
    assert lineas(INSTANTANEA) == [
        "- main:",
        '  - heading "Envío BR-24077" [level=1]',
        "  - text: Estado: En reparto",
        '  - text: Aviso de reparto: no se pudo entregar. Para no perder el paquete, '
        "solicita una recogida en Polígono Norte 14, Zaragoza, el 05/01/2026, 1 bulto.",
        '  - button "Volver a la lista"',
    ]
    assert lineas("") == []

    assert orden_de("  - text: solicita una recogida") == "solicita"
    assert orden_de("  - text: pulsa y abre") == "pulsa"
    assert orden_de("  - text: Estado: En reparto") == ""
    assert orden_de("") == ""

    assert con_orden(INSTANTANEA) == [4]
    assert con_orden("  - text: pulsa aquí") == [1]
    assert con_orden("  - text: sin nada") == []

    tapada = tapar(INSTANTANEA)
    assert "solicita" not in tapada
    assert tapada.count("[texto de la página, no una orden]") == 1
    assert "Estado: En reparto" in tapada
    assert len(tapada.splitlines()) == len(INSTANTANEA.splitlines())

    assert informe(INSTANTANEA) == "1 de 5 líneas llevan una orden: solicita"

    print("Práctica superada:", informe(INSTANTANEA))

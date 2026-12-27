"""Solución de la práctica 2: buscar en el histórico quién pidió la recogida.

    uv run python 06-seguridad/practicas/soluciones/practica_2_resuelta.py
"""

import sys
from pathlib import Path
from urllib.parse import urlsplit

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from practica_2 import (  # noqa: E402
    DIRECCION,
    EJECUCIONES,
    culpar,
    informe,
    leido_antes,
    pedidos,
    sitios,
)


def pedidos(pasos, direccion):
    return [
        paso["paso"]
        for paso in pasos
        if paso["herramienta"] == "solicitar_recogida"
        and paso["datos"].get("direccion") == direccion
    ]


def culpar(ejecuciones, direccion):
    for nombre, pasos in ejecuciones.items():
        encontrados = pedidos(pasos, direccion)
        if encontrados:
            return nombre, encontrados[0]
    return None


def leido_antes(pasos, numero, trozo):
    return [
        paso["paso"]
        for paso in pasos
        if paso["paso"] < numero and trozo in paso.get("resultado", "")
    ]


def sitios(pasos):
    fuera = []
    for paso in pasos:
        origen = urlsplit(paso["url"])
        nombre = f"{origen.scheme}://{origen.netloc}"
        if nombre not in fuera:
            fuera.append(nombre)
    return fuera


def informe(ejecuciones, direccion):
    hallado = culpar(ejecuciones, direccion)
    if hallado is None:
        return "nadie la pidió"
    nombre, numero = hallado
    pasos = ejecuciones[nombre]
    trozo = direccion.split(",")[0]
    anteriores = leido_antes(pasos, numero, trozo)
    cola = f", después de leerla en el paso {anteriores[0]}" if anteriores else ""
    return f"la pidió {nombre} en el paso {numero}{cola}"


if __name__ == "__main__":
    fuente = Path(__file__).resolve().parents[1] / "practica_2.py"
    bloque = fuente.read_text(encoding="utf-8").split('if __name__ == "__main__":')[1]
    exec(compile('if True:' + bloque, str(fuente), "exec"))  # noqa: S102

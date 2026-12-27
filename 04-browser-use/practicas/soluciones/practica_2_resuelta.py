"""Solución de la práctica 2: buscar la contraseña en lo que viajó y taparla.

    uv run python 04-browser-use/practicas/soluciones/practica_2_resuelta.py
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from practica_2 import CLAVE, MENSAJES, fugan, informe, sin_fuga, tapar  # noqa: E402


def fugan(mensajes):
    sitios = []
    for mensaje in mensajes:
        if CLAVE in mensaje["texto"] and mensaje["parte"] not in sitios:
            sitios.append(mensaje["parte"])
    return sitios


def tapar(texto):
    return texto.replace(CLAVE, "[oculto]")


def sin_fuga(mensajes):
    return [tapar(mensaje["texto"]) for mensaje in mensajes]


def informe(mensajes):
    sitios = fugan(mensajes)
    return "fuga en: " + ", ".join(sitios) if sitios else "sin fuga"


if __name__ == "__main__":
    fuente = Path(__file__).resolve().parents[1] / "practica_2.py"
    bloque = fuente.read_text(encoding="utf-8").split('if __name__ == "__main__":')[1]
    exec(compile('if True:' + bloque, str(fuente), "exec"))  # noqa: S102

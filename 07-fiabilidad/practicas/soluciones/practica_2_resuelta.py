"""Solución de la práctica 2: qué localizador sigue apuntando al botón.

    uv run python 07-fiabilidad/practicas/soluciones/practica_2_resuelta.py
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from practica_2 import (  # noqa: E402
    INSTANTANEA,
    LOCALIZADORES,
    OBSOLETO,
    elegibles,
    encuentran,
    estable,
    informe,
    lineas,
)


def lineas(instantanea):
    return [linea.strip() for linea in instantanea.splitlines() if linea.strip()]


def encuentran(instantanea, nombre):
    if not nombre:
        return 0
    buscado = f'- button "{nombre}"'
    return sum(1 for linea in lineas(instantanea) if linea == buscado)


def estable(localizador):
    return not any(marca in localizador for marca in OBSOLETO)


def elegibles(instantanea, localizadores):
    return [
        texto
        for texto, nombre in localizadores
        if estable(texto) and encuentran(instantanea, nombre) == 1
    ]


def informe(instantanea, localizadores):
    buenos = elegibles(instantanea, localizadores)
    base = f"{len(buenos)} de {len(localizadores)} sirven"
    return base + (": " + ", ".join(buenos) if buenos else "")


if __name__ == "__main__":
    fuente = Path(__file__).resolve().parents[1] / "practica_2.py"
    bloque = fuente.read_text(encoding="utf-8").split('if __name__ == "__main__":')[1]
    exec(compile('if True:' + bloque, str(fuente), "exec"))  # noqa: S102

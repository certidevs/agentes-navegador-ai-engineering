"""Solución de la práctica 1: cuánto esperar, según las muestras medidas.

    uv run python 07-fiabilidad/practicas/soluciones/practica_1_resuelta.py
"""

import statistics
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from practica_1 import (  # noqa: E402
    MARGEN,
    MUESTRAS,
    informe,
    leyo_antes,
    medianas,
    tiempo_seguro,
)


def leyo_antes(muestra):
    return muestra["tras_2s"] != "vacío"


def medianas(muestras):
    por_demora = {}
    for muestra in muestras:
        por_demora.setdefault(muestra["demora"], []).append(muestra["espera_adicional"])
    return {demora: statistics.median(valores) for demora, valores in por_demora.items()}


def tiempo_seguro(muestras):
    if not muestras:
        return MARGEN
    return round(max(m["espera_adicional"] for m in muestras) + MARGEN, 1)


def informe(muestras):
    leidas = sum(leyo_antes(m) for m in muestras)
    return (
        f"{len(muestras)} muestras, {leidas} leídas antes de esperar, "
        f"espera segura {tiempo_seguro(muestras)} s"
    )


if __name__ == "__main__":
    fuente = Path(__file__).resolve().parents[1] / "practica_1.py"
    bloque = fuente.read_text(encoding="utf-8").split('if __name__ == "__main__":')[1]
    exec(compile('if True:' + bloque, str(fuente), "exec"))  # noqa: S102

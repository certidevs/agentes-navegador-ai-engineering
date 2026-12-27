"""Solución de la práctica 3: comparar lo que dijo el agente con el portal.

    uv run python 04-browser-use/practicas/soluciones/practica_3_resuelta.py
"""

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from practica_3 import (  # noqa: E402
    DICHAS,
    SERVIDOR,
    buscar,
    coincide,
    fallan,
    filas,
    informe,
)


def filas(servidor):
    return [json.loads(linea) for linea in servidor.splitlines() if linea.strip()]


def buscar(filas_guardadas, referencia):
    if referencia is None:
        return None
    for fila in filas_guardadas:
        if fila["numero"] == referencia:
            return fila
    return None


def coincide(dicha, servidor):
    guardada = buscar(filas(servidor), dicha["referencia"])
    return guardada is not None and guardada["fecha"] == dicha["fecha"]


def fallan(dichas, servidor):
    return [d["numero"] for d in dichas if not coincide(d, servidor)]


def informe(dichas, servidor):
    malos = fallan(dichas, servidor)
    base = f"{len(dichas) - len(malos)} de {len(dichas)} coinciden"
    return base + ("; fallan " + ", ".join(str(n) for n in malos) if malos else "")


if __name__ == "__main__":
    fuente = Path(__file__).resolve().parents[1] / "practica_3.py"
    bloque = fuente.read_text(encoding="utf-8").split('if __name__ == "__main__":')[1]
    exec(compile('if True:' + bloque, str(fuente), "exec"))  # noqa: S102

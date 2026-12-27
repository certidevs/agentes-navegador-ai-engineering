"""Solución de la práctica 1: leer la instantánea a mano.

    uv run python 02-instantanea/practicas/soluciones/practica_1_resuelta.py
"""

import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from practica_1 import INSTANTANEA, lineas, referencia, roles, sangria, sin_nombre  # noqa: E402

CONTROL = re.compile(r"^\s*-\s+(button|checkbox|combobox|link|radio|searchbox|spinbutton|textbox)\b")
NOMBRE = re.compile(r'"([^"]*)"')
REF = re.compile(r"\[ref=(e\d+)\]")


def sangria(linea):
    return len(linea) - len(linea.lstrip())


def roles(texto):
    cuentas = {}
    for linea in lineas(texto):
        rol = linea.strip().lstrip("-").strip().split('"')[0].split(":")[0].strip()
        cuentas[rol] = cuentas.get(rol, 0) + 1
    return cuentas


def referencia(linea):
    coincidencia = REF.search(linea)
    return coincidencia.group(1) if coincidencia else None


def sin_nombre(texto):
    return [
        linea.strip().lstrip("- ").strip()
        for linea in lineas(texto)
        if CONTROL.match(linea) and not NOMBRE.search(linea)
    ]


def localizador(rol, nombre):
    return f'page.get_by_role("{rol}", name="{nombre}")'


if __name__ == "__main__":
    assert sangria("    - cell \"BR-24011\"") == 4
    assert sangria("- main:") == 0

    cuentas = roles(INSTANTANEA)
    assert cuentas == {"table": 1, "rowgroup": 1, "row": 2, "cell": 5,
                       "button": 2, "checkbox": 2, "textbox": 1}, cuentas

    assert referencia('- checkbox "Seguir BR-24077" [ref=e33]') == "e33"
    assert referencia('- checkbox "Seguir BR-24077"') is None
    assert sin_nombre(INSTANTANEA) == ["textbox"]
    assert localizador("checkbox", "Seguir BR-24077") == (
        'page.get_by_role("checkbox", name="Seguir BR-24077")'
    )

    print("Práctica superada:", len(cuentas), "roles distintos en la instantánea")

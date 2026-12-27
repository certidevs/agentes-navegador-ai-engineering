"""Solución de la práctica 2: comparar dos instantáneas.

    uv run python 02-instantanea/practicas/soluciones/practica_2_resuelta.py
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from practica_2 import (  # noqa: E402
    ANTES,
    DESPUES,
    OTRA_PAGINA,
    diferencia,
    informe,
    lineas,
    solo_una_cosa,
)


def cambiadas(antes, despues):
    una, otra = lineas(antes), lineas(despues)
    return [
        (indice, anterior, nuevo)
        for indice, (anterior, nuevo) in enumerate(zip(una, otra))
        if anterior != nuevo
    ]


def diferencia(antes, despues):
    una, otra = lineas(antes), lineas(despues)
    comunes = min(len(una), len(otra))
    return {
        "añadidas": otra[comunes:],
        "quitadas": una[comunes:],
        "cambiadas": cambiadas(antes, despues),
    }


def solo_una_cosa(antes, despues):
    cosas = diferencia(antes, despues)
    return (
        not cosas["añadidas"]
        and not cosas["quitadas"]
        and len(cosas["cambiadas"]) == 1
    )


def informe(antes, despues):
    cosas = diferencia(antes, despues)
    total = len(cosas["añadidas"]) + len(cosas["quitadas"]) + len(cosas["cambiadas"])
    if total == 0:
        return "no cambia nada"
    if solo_una_cosa(antes, despues):
        linea = cosas["cambiadas"][0][2]
        rol = linea.lstrip("- ").split('"')[0].split(":")[0].strip()
        return f"cambia 1 línea: {rol}"
    return f"cambian {total} cosas en {total} líneas"


if __name__ == "__main__":
    assert lineas(ANTES)[0] == '- table "Envíos":'
    assert len(lineas(ANTES)) == 5

    assert cambiadas(ANTES, DESPUES) == [
        (2, '- checkbox "Seguir BR-24011"', '- checkbox "Seguir BR-24011" [checked]')
    ]
    assert diferencia(ANTES, DESPUES) == {
        "añadidas": [], "quitadas": [],
        "cambiadas": [(2, '- checkbox "Seguir BR-24011"',
                       '- checkbox "Seguir BR-24011" [checked]')],
    }
    assert solo_una_cosa(ANTES, DESPUES) is True
    assert solo_una_cosa(ANTES, OTRA_PAGINA) is False
    assert informe(ANTES, DESPUES) == "cambia 1 línea: checkbox"
    assert informe(ANTES, OTRA_PAGINA).startswith("cambian")

    print("Práctica superada:", informe(ANTES, DESPUES))

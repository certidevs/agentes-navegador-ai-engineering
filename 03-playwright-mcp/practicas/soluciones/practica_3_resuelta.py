"""Solución de la práctica 3: la sesión guardada en un fichero.

    uv run python 03-playwright-mcp/practicas/soluciones/practica_3_resuelta.py
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from practica_3 import (  # noqa: E402
    AHORA,
    DEMASIADO_TARDE,
    SESION,
    almacenado,
    argumentos,
    caducadas,
    informe,
    origenes,
    sirve,
    vivas,
)


def _viva(cookie, ahora):
    return cookie["expires"] in (-1, 0) or cookie["expires"] > ahora


def vivas(estado, ahora):
    return [c["name"] for c in estado["cookies"] if _viva(c, ahora)]


def caducadas(estado, ahora):
    return [c["name"] for c in estado["cookies"] if not _viva(c, ahora)]


def sirve(estado, ahora):
    return any(c["name"] == "sesion" and _viva(c, ahora) for c in estado["cookies"])


def origenes(estado):
    return [o["origin"] for o in estado["origins"]]


def almacenado(estado, origen):
    for origen_guardado in estado["origins"]:
        if origen_guardado["origin"] == origen:
            return {dato["name"]: dato["value"] for dato in origen_guardado["localStorage"]}
    return {}


def argumentos(fichero):
    return ["--isolated", "--storage-state", fichero]


def informe(estado, ahora, fichero):
    del fichero
    vivan = len(vivas(estado, ahora))
    estado_de = "sirve" if sirve(estado, ahora) else "caducó"
    return (
        f"{len(estado['cookies'])} cookies, {vivan} {'viva' if vivan == 1 else 'vivas'}, "
        f"{len(origenes(estado))} origen, la sesión {estado_de}"
    )


if __name__ == "__main__":
    assert vivas(SESION, AHORA) == ["cookies", "sesion"]
    assert caducadas(SESION, AHORA) == []
    assert vivas(SESION, DEMASIADO_TARDE) == ["cookies"]
    assert caducadas(SESION, DEMASIADO_TARDE) == ["sesion"]

    assert sirve(SESION, AHORA) is True
    assert sirve(SESION, DEMASIADO_TARDE) is False
    assert sirve({"cookies": [], "origins": []}, AHORA) is False

    assert origenes(SESION) == ["http://127.0.0.1:8931"]
    assert almacenado(SESION, "http://127.0.0.1:8931") == {"vista": "compacta"}
    assert almacenado(SESION, "http://otro.origen") == {}

    assert argumentos("datos/sesion-portal.json") == [
        "--isolated", "--storage-state", "datos/sesion-portal.json",
    ]

    assert informe(SESION, AHORA, "datos/sesion-portal.json") == (
        "2 cookies, 2 vivas, 1 origen, la sesión sirve"
    )
    assert informe(SESION, DEMASIADO_TARDE, "datos/sesion-portal.json") == (
        "2 cookies, 1 viva, 1 origen, la sesión caducó"
    )

    print("Práctica superada:", informe(SESION, AHORA, "datos/sesion-portal.json"))

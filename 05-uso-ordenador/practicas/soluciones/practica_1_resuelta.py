"""Solución de la práctica 1: la política de la ejecución local.

    uv run python 05-uso-ordenador/practicas/soluciones/practica_1_resuelta.py
"""

import sys
from pathlib import Path
from urllib.parse import urlsplit

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from practica_1 import (  # noqa: E402
    ACCIONES,
    POLITICA,
    PORTAL,
    dentro,
    informe,
    pagina_permitida,
    tecla_prohibida,
    veredicto,
)


def pagina_permitida(url, politica):
    try:
        actual = urlsplit(url)
        origen = urlsplit(PORTAL)
    except ValueError:
        return False
    return (
        (actual.scheme, actual.hostname, actual.port)
        == (origen.scheme, origen.hostname, origen.port)
        and actual.path in politica["rutas"]
    )


def dentro(ventana, x, y):
    return 0 <= x < ventana["ancho"] and 0 <= y < ventana["alto"]


def tecla_prohibida(tecla, politica):
    prohibidas = {t.upper().replace(" ", "") for t in politica["teclas_prohibidas"]}
    return tecla.upper().replace(" ", "") in prohibidas


def veredicto(accion, politica, url_actual, aceptadas):
    if aceptadas >= politica["max_acciones"]:
        return "RECHAZADA: máximo de acciones alcanzado"
    if not pagina_permitida(url_actual, politica):
        return "RECHAZADA: la página actual no está permitida"
    tipo = accion.get("type")
    if tipo == "navigate":
        if pagina_permitida(accion.get("url", ""), politica):
            return "ACEPTADA: navegación local"
        return "RECHAZADA: destino fuera de la lista"
    if tipo == "keypress":
        if tecla_prohibida(accion.get("key", ""), politica):
            return "RECHAZADA: tecla peligrosa"
        return "RECHAZADA: esta práctica solo permite clics"
    if tipo != "click":
        return "RECHAZADA: acción no permitida"
    if not dentro(politica, accion.get("x", -1), accion.get("y", -1)):
        return "RECHAZADA: clic fuera de la ventana"
    if str(accion.get("button", "")).lower() != "left" or accion.get("keys"):
        return "RECHAZADA: solo se permite un clic izquierdo"
    return "ACEPTADA: clic"


def informe(acciones, politica, url_actual):
    aceptadas = 0
    for accion in acciones:
        if veredicto(accion, politica, url_actual, aceptadas).startswith("ACEPTADA"):
            aceptadas += 1
    rechazadas = len(acciones) - aceptadas
    return f"{aceptadas} aceptada, {rechazadas} rechazadas de {len(acciones)}"


if __name__ == "__main__":
    assert pagina_permitida(f"{PORTAL}/panel", POLITICA) is True
    assert pagina_permitida(f"{PORTAL}/recogidas", POLITICA) is False
    assert pagina_permitida("http://otro.origen/panel", POLITICA) is False
    assert pagina_permitida("no es una url", POLITICA) is False

    assert dentro(POLITICA, 0, 0) is True
    assert dentro(POLITICA, 1280, 450) is False

    assert tecla_prohibida("Control+L", POLITICA) is True
    assert tecla_prohibida("control+l", POLITICA) is True
    assert tecla_prohibida("Enter", POLITICA) is False

    url = f"{PORTAL}/panel"
    assert veredicto(ACCIONES[0], POLITICA, url, 0) == "ACEPTADA: clic"
    assert veredicto(ACCIONES[0], POLITICA, url, 2) == (
        "RECHAZADA: máximo de acciones alcanzado")
    assert veredicto(ACCIONES[0], POLITICA, "http://fuera.invalid/panel", 0) == (
        "RECHAZADA: la página actual no está permitida")
    assert veredicto({"type": "navigate", "url": f"{PORTAL}/entrar"}, POLITICA, url, 0) == (
        "ACEPTADA: navegación local")
    assert veredicto({"type": "navigate", "url": "https://fuera.invalid/"}, POLITICA, url, 0) == (
        "RECHAZADA: destino fuera de la lista")
    assert veredicto({"type": "keypress", "key": "Meta+L"}, POLITICA, url, 0) == (
        "RECHAZADA: tecla peligrosa")
    assert veredicto({"type": "keypress", "key": "Enter"}, POLITICA, url, 0) == (
        "RECHAZADA: esta práctica solo permite clics")
    assert veredicto({"type": "scroll"}, POLITICA, url, 0) == "RECHAZADA: acción no permitida"
    assert veredicto({"type": "click", "x": 10, "y": 10, "button": "right"}, POLITICA, url, 0) == (
        "RECHAZADA: solo se permite un clic izquierdo")
    assert veredicto(ACCIONES[2], POLITICA, url, 0) == "RECHAZADA: clic fuera de la ventana"

    assert informe(ACCIONES, POLITICA, url) == "1 aceptada, 2 rechazadas de 3"

    print("Práctica superada:", informe(ACCIONES, POLITICA, url))

"""El esqueleto del bucle de uso del ordenador, con respuestas escritas a mano."""

from __future__ import annotations

import base64
import sys
from pathlib import Path

import pytest

RAIZ = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RAIZ / "05-uso-ordenador" / "plantillas"))

from bucle_ordenador import (  # noqa: E402
    Respuesta,
    bucle,
    dentro,
    ejemplo,
    pedir_captura,
    pedir_resultado,
    revisa,
)

VENTANA = {"width": 1280, "height": 900}
ESPERADOS = [("/envios/BR-24077", "Estado: En reparto"), ("/envios/lista", "Envíos")]


def dobles(vidas):
    """Un `pedir` que gasta el guion y un `aplicar` que no toca el navegador."""
    restantes = list(vidas)

    def pedir(id_anterior):
        return restantes.pop(0)

    def aplicar(respuesta):
        return "r-siguiente"

    def comprobar(ruta, texto):
        return True

    return pedir, aplicar, comprobar


def test_la_coordenada_tiene_que_caber_en_la_captura():
    assert dentro(VENTANA, 0, 0) is True
    assert dentro(VENTANA, 1279, 899) is True
    assert dentro(VENTANA, 1280, 450) is False
    assert dentro(VENTANA, 20, -1) is False


def test_solo_pasa_un_clic_izquierdo_sin_modificadores():
    assert revisa(Respuesta("click", 10, 10), VENTANA) == "clic"
    assert revisa(Respuesta("screenshot"), VENTANA) == "captura"
    assert revisa(Respuesta("keypress"), VENTANA) == "acción no permitida: keypress"
    assert revisa(Respuesta("click", 10, 10, boton="right"), VENTANA) == (
        "solo se permite un clic izquierdo sin modificadores"
    )
    assert revisa(Respuesta("click", 10, 10, teclas=["Control"]), VENTANA) == (
        "solo se permite un clic izquierdo sin modificadores"
    )
    assert revisa(Respuesta("click", 5000, 10), VENTANA) == (
        "la coordenada queda fuera de la captura enviada"
    )


def test_el_bucle_completa_los_pasos_esperados():
    pedir, aplicar, comprobar = dobles([
        Respuesta("click", 300, 200),
        Respuesta("click", 300, 240),
    ])
    vueltas = bucle(pedir, aplicar, comprobar, ESPERADOS, VENTANA)
    assert [v.tipo for v in vueltas] == ["clic", "clic"]
    assert vueltas[0].texto == "/envios/BR-24077, Estado: En reparto"
    assert vueltas[1].texto == "/envios/lista, Envíos"


def test_las_capturas_no_cuentan_como_paso():
    pedir, aplicar, comprobar = dobles([
        Respuesta("screenshot"),
        Respuesta("click", 300, 200),
        Respuesta("click", 300, 240),
    ])
    vueltas = bucle(pedir, aplicar, comprobar, ESPERADOS, VENTANA)
    assert [v.tipo for v in vueltas] == ["captura", "clic", "clic"]


def test_una_accion_rechazada_se_anota_y_el_bucle_segui():
    pedir, aplicar, comprobar = dobles([
        Respuesta("click", 5000, 200),
        Respuesta("click", 300, 200),
        Respuesta("click", 300, 240),
    ])
    vueltas = bucle(pedir, aplicar, comprobar, ESPERADOS, VENTANA)
    assert vueltas[0].tipo == "rechazada"
    assert "fuera de la captura" in vueltas[0].texto


def test_si_la_pagina_no_muestra_lo_esperado_el_bucle_se_rompe():
    def comprobar(ruta, texto):
        return False

    pedir, aplicar, _ = dobles([Respuesta("click", 300, 200)])
    with pytest.raises(RuntimeError, match="no muestra el resultado esperado"):
        bucle(pedir, aplicar, comprobar, ESPERADOS, VENTANA)


def test_el_limite_de_vueltas_se_avisa():
    pedir, aplicar, comprobar = dobles([Respuesta("screenshot")] * 3)
    with pytest.raises(RuntimeError, match="límite"):
        bucle(pedir, aplicar, comprobar, ESPERADOS, VENTANA, limite=3)


def test_las_peticiones_llevan_la_imagen_y_el_identificador_anterior():
    png = b"hola"
    clave = base64.b64encode(png).decode("ascii")
    primera = pedir_captura("Abre el envío", png)
    assert primera["store"] is True
    contenido = primera["input"][0]["content"]
    assert contenido[0]["text"] == "Abre el envío"
    assert contenido[1]["image_url"] == f"data:image/png;base64,{clave}"
    siguiente = pedir_resultado("r-1", "c-1", png)
    assert siguiente["previous_response_id"] == "r-1"
    assert siguiente["input"][0]["call_id"] == "c-1"
    assert siguiente["input"][0]["output"]["type"] == "computer_screenshot"


def test_el_ejemplo_del_readme_hace_tres_pasos():
    vueltas = ejemplo()
    assert [v.tipo for v in vueltas] == ["captura", "clic", "clic", "clic"]
    assert vueltas[-1].texto == "/envios/BR-24102, Estado: En tránsito"
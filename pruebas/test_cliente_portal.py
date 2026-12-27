"""Las piezas listas para llevarse a un proyecto propio.

No usan la red ni la API: el cliente lleva un transporte falso y el auditor lee
las instantáneas guardadas en `pruebas/datos/`.
"""

from __future__ import annotations

import sys
import urllib.error
from pathlib import Path

import pytest

RAIZ = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RAIZ / "01-cuando-usar" / "plantillas"))

from cliente_portal import (  # noqa: E402
    Cliente,
    EnvioNoEncontrado,
    PortalNoDisponible,
)


def transporte_falso(respuestas):
    """Un transporte que contesta con lo que le digas, en orden."""
    llamadas = []

    def transporte(direccion, espera):
        llamadas.append((direccion, espera))
        resultado = respuestas[len(llamadas) - 1]
        if isinstance(resultado, Exception):
            raise resultado
        return resultado

    return transporte, llamadas


def cliente_con(respuestas, **opciones):
    transporte, llamadas = transporte_falso(respuestas)
    opciones.setdefault("retroceso", 0)
    return Cliente(base="http://portal.invalid", transporte=transporte, **opciones), llamadas


def test_un_envio_que_existe():
    cliente, llamadas = cliente_con([(200, b'{"codigo": "BR-24077", "estado": "En reparto"}')])
    assert cliente.estado_envio("BR-24077")["estado"] == "En reparto"
    assert llamadas == [("http://portal.invalid/api/envios/BR-24077", 2.0)]


def test_un_envio_que_no_existe_no_se_reintenta():
    error = urllib.error.HTTPError("http://portal.invalid", 404, "No encontrado", {}, None)
    cliente, llamadas = cliente_con([error])
    with pytest.raises(EnvioNoEncontrado):
        cliente.estado_envio("BR-00000")
    assert len(llamadas) == 1, "Un 404 es una respuesta: no se reintenta"


def test_reintenta_hasta_que_responde():
    caido = ConnectionError("conexión rechazada")
    cliente, llamadas = cliente_con([caido, caido, (200, b'{"estado": "Entregado"}')])
    assert cliente.estado_envio("BR-24011")["estado"] == "Entregado"
    assert len(llamadas) == 3


def test_se_rinde_despues_de_todos_los_intentos():
    caido = ConnectionError("conexión rechazada")
    cliente, llamadas = cliente_con([caido, caido], intentos=2)
    with pytest.raises(PortalNoDisponible):
        cliente.estado_envio("BR-24011")
    assert len(llamadas) == 2, "No debe pasar del número de intentos"


def test_un_500_se_reintenta():
    error = urllib.error.HTTPError("http://portal.invalid", 500, "Error", {}, None)
    cliente, llamadas = cliente_con([error, (200, b'{"estado": "En reparto"}')])
    assert cliente.estado_envio("BR-24077")["estado"] == "En reparto"
    assert len(llamadas) == 2


def test_cada_intento_queda_registrado():
    caido = ConnectionError("conexión rechazada")
    cliente, _ = cliente_con([caido, (200, b'{"estado": "Entregado"}')])
    cliente.estado_envio("BR-24011")
    codigos = [registro["codigo"] for registro in cliente.intentos_hechos]
    assert codigos == [None, 200]
    assert all("segundos" in registro for registro in cliente.intentos_hechos)


def test_consultar_vacia_lo_que_no_encuentra():
    no_encontrado = urllib.error.HTTPError("http://portal.invalid", 404, "No encontrado", {}, None)
    cliente, _ = cliente_con([
        (200, b'{"estado": "Entregado"}'),
        no_encontrado,
        (200, b'{"estado": "En reparto"}'),
    ])
    estados = cliente.consultar(["BR-24011", "BR-00000", "BR-24077"])
    assert estados == {"BR-24011": "Entregado", "BR-00000": None, "BR-24077": "En reparto"}
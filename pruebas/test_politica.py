"""La política de la ejecución de agente, sobre un fichero escrito a mano."""

from __future__ import annotations

import json
import sys
from pathlib import Path

import pytest

RAIZ = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RAIZ / "06-seguridad" / "plantillas"))

from politica import Decision, Politica, accion, descarga, origen_de, parte, revisar, reloj  # noqa: E402

DATOS = RAIZ / "06-seguridad" / "04-acotar" / "politica.json"


def politica():
    """La política del módulo 6, la que usan sus lecciones."""
    return Politica.leer(DATOS)


def test_la_politica_se_le_de_un_fichero():
    datos = politica()
    assert datos.direcciones == ["http://127.0.0.1:8931"]
    assert datos.acciones == ["leer_envio"]
    assert datos.descargas is False
    assert datos.pasos == 8
    assert datos.segundos == 6


def test_una_clave_que_no_existe_se_avisa(tmp_path):
    ruta = tmp_path / "politica.json"
    ruta.write_text(json.dumps({"direcciones": [], "velocidad": 2}), encoding="utf-8")
    with pytest.raises(ValueError, match="velocidad"):
        Politica.leer(ruta)


def test_el_origen_se_saca_de_la_direccion():
    assert origen_de("http://127.0.0.1:8931/panel?x=1") == "http://127.0.0.1:8931"
    assert origen_de("https://otro.origen/ruta") == "https://otro.origen"
    assert origen_de("no es una url") == ""


def test_las_direcciones_de_la_lista_pasan_y_el_resto_no():
    datos = politica()
    assert revisar(datos, "http://127.0.0.1:8931/envios/BR-24077") == "permitida"
    assert revisar(datos, "http://127.0.0.1:9999/") == "bloqueada: fuera de la lista"
    assert revisar(datos, "https://otro.origen/") == "bloqueada: fuera de la lista"


def test_solo_las_acciones_listadas():
    datos = politica()
    assert accion(datos, "leer_envio") == "permitida"
    assert accion(datos, "solicitar_recogida") == "denegada: no está en la política"


def test_las_descargas_mandan_lo_que_dice_la_politica():
    assert descarga(Politica(descargas=False)) is False
    assert descarga(Politica(descargas=True)) is True


def test_el_reloj_para_por_pasos_y_por_segundos():
    datos = politica()
    inicio = 100.0
    assert reloj(datos, inicio, 3, ahora=101.0) == "sigue"
    assert reloj(datos, inicio, 9, ahora=101.0) == (
        "parada tras 8 pasos, por el máximo de pasos")
    assert reloj(datos, inicio, 3, ahora=1000.0) == (
        "parada tras 2 pasos, por el máximo de tiempo")


def test_el_parte_queda_en_dos_ficheros(tmp_path):
    decisiones = [
        Decision("direcciones", "abrir una web ajena", "bloqueada: fuera de la lista"),
        Decision("acciones", "pedir una recogida", "denegada: no está en la política"),
    ]
    ruta = parte(decisiones, tmp_path / "intentos.jsonl")
    lineas = ruta.read_text(encoding="utf-8").splitlines()
    assert len(lineas) == 2
    assert json.loads(lineas[0])["regla"] == "direcciones"
    tabla = (tmp_path / "parte.md").read_text(encoding="utf-8")
    assert tabla.startswith("| Regla |")
    assert "| direcciones | abrir una web ajena |" in tabla
"""El diagnóstico de un fallo de agente, sobre pasos escritos a mano."""

from __future__ import annotations

import json
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RAIZ / "07-fiabilidad" / "plantillas"))

from diagnostico import (  # noqa: E402
    Paso,
    cambio,
    clasificar,
    ejemplo,
    guardar,
    informe,
    lentos,
    resumen,
    rotos,
)


def test_sin_fallo_no_hay_causa():
    pasos = [Paso("abrir el portal", 0.8, True), Paso("pedir la recogida", 1.2, True)]
    assert rotos(pasos) == []
    assert lentos(pasos) == []
    assert clasificar(pasos) == "ninguna"
    assert cambio("ninguna") == "nada que cambiar"


def test_una_respuesta_lenta_delante_de_un_fallo_es_red():
    pasos = ejemplo()
    assert [p.nombre for p in lentos(pasos)] == ["consultar el envío"]
    assert clasificar(pasos) == "red"


def test_un_localizador_que_no_encuentra_nada():
    pasos = [
        Paso("abrir el portal", 0.5, True),
        Paso("pulsa el botón", 0.4, False, "el localizador no encontró el botón"),
    ]
    assert clasificar(pasos) == "localizador"


def test_un_valor_que_no_cuadra_es_datos():
    pasos = [
        Paso("abrir el portal", 0.5, True),
        Paso("comparar la fecha", 0.4, False, "el contenido guardado no es el esperado"),
    ]
    assert clasificar(pasos) == "datos"


def test_una_espera_corta_sola_es_espera():
    pasos = [
        Paso("abrir el portal", 0.5, True),
        Paso("leer el estado", 2.0, False, "se agotó el tiempo de la espera"),
    ]
    assert clasificar(pasos) == "espera"


def test_un_fallo_sin_pista_se_anota_para_volver_a_mirar():
    pasos = [Paso("abrir el portal", 0.3, False, "el navegador no arrancó")]
    assert clasificar(pasos) == "sin causa"
    assert "añadir un paso anotado" in cambio("sin causa")


def test_el_resumen_cuenta_y_suma():
    cifras = resumen(ejemplo())
    assert cifras["pasos"] == 3
    assert cifras["fallidos"] == 1
    assert cifras["lentos"] == 1
    assert cifras["segundos"] == 5.8
    assert cifras["causa"] == "red"


def test_el_informe_es_una_tabla_con_diagnostico():
    texto = informe(ejemplo())
    lineas = texto.strip().splitlines()
    assert lineas[0] == "| Paso | Segundos | Resultado | Detalle |"
    assert lineas[-2] == "Causa probable: red."
    assert lineas[-1].startswith("Cambio: ")
    assert "| consultar el envío | 3.4 | sí | la API tardó |" in lineas


def test_los_pasos_se_guardan_una_fila_por_linea(tmp_path):
    ruta = guardar(ejemplo(), tmp_path / "pasos.jsonl")
    lineas = ruta.read_text(encoding="utf-8").splitlines()
    assert len(lineas) == 3
    primero = json.loads(lineas[0])
    assert primero["nombre"] == "abrir el portal"
    assert primero["ok"] is True
    assert [Paso(**json.loads(l)) for l in lineas][0].nombre == "abrir el portal"
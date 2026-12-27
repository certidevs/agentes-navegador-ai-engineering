"""El evaluador de tareas de agente, sobre intentos medidos a mano."""

from __future__ import annotations

import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RAIZ / "04-browser-use" / "plantillas"))

from evaluar_agente import (  # noqa: E402
    Intento,
    ejemplo,
    guardar,
    informe,
    medir,
)


def intentos():
    return [
        Intento("base", 1, 12, 40.0, 0.0020, True),
        Intento("base", 2, 14, 44.0, 0.0020, False),
        Intento("base", 3, 12, 42.0, None, True),
        Intento("lenta", 1, 20, 90.0, 0.0040, True),
    ]


def test_cada_variante_con_sus_cifras():
    cifras = medir(intentos())
    assert set(cifras) == {"base", "lenta"}
    base = cifras["base"]
    assert base["intentos"] == 3
    assert base["aciertos"] == 2
    assert base["tasa"] == 2 / 3
    assert base["pasos_medios"] == 12
    assert base["segundos_medianos"] == 42.0


def test_el_coste_se_cuenta_solo_con_lo_que_se_mide():
    base = medir(intentos())["base"]
    assert base["con_coste"] is True
    assert base["coste_total"] == 0.0040
    # Dos aciertos y uno de ellos sin coste medido.
    assert base["coste_por_acierto"] == 0.0020


def test_sin_coste_medido_el_informe_lo_dice():
    sin = medir([Intento("barata", 1, 5, 3.0, None, True)])["barata"]
    assert sin["con_coste"] is False
    assert sin["coste_total"] == 0
    assert sin["coste_por_acierto"] is None
    texto = informe({"barata": sin})
    assert "sin dato" in texto
    assert "no calculable" in texto


def test_una_variante_sin_aciertos_no_divide():
    grupo = medir([Intento("mala", 1, 9, 10.0, 0.0010, False)])["mala"]
    assert grupo["aciertos"] == 0
    assert grupo["tasa"] == 0.0
    assert grupo["coste_por_acierto"] is None


def test_el_informe_es_una_tabla_con_una_fila_por_variante():
    texto = informe(medir(intentos()))
    lineas = texto.strip().splitlines()
    assert lineas[0].startswith("| Variante |")
    assert len(lineas) == 2 + 2
    assert lineas[2].startswith("| base |")
    assert " 67% " in lineas[2]
    assert texto.endswith("\n")


def test_los_intentos_se_guardan_una_fila_por_linea(tmp_path):
    destino = guardar(intentos(), tmp_path / "salidas" / "intentos.jsonl")
    lineas = destino.read_text(encoding="utf-8").splitlines()
    assert len(lineas) == 4
    assert lineas[0].startswith('{"variante": "base"')
    assert medir([Intento(**__import__("json").loads(linea)) for linea in lineas])


def test_el_ejemplo_del_readme_tiene_dos_variantes():
    cifras = medir(ejemplo())
    assert set(cifras) == {"base", "revisar_fecha"}
    assert cifras["revisar_fecha"]["aciertos"] == 4
    assert cifras["base"]["aciertos"] == 3
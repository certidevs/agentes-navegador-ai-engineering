"""El auditor de instantáneas, sobre instantáneas guardadas del portal."""

from __future__ import annotations

import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RAIZ / "02-instantanea" / "plantillas"))

from auditor_instantanea import (  # noqa: E402
    analizar,
    a_json,
    guardar,
    informe_markdown,
)

DATOS = Path(__file__).resolve().parent / "datos"


def informe(nombre):
    return analizar((DATOS / nombre).read_text(encoding="utf-8"), pagina=nombre)


def test_el_formulario_con_defectos_tiene_tres():
    datos = informe("formulario-antes.yml")
    assert len(datos.defectos) == 3, datos.defectos
    assert any("textbox" in defecto for defecto in datos.defectos)
    assert any("img" in defecto for defecto in datos.defectos)


def test_el_formulario_corregido_no_tiene_defectos():
    datos = informe("formulario-despues.yml")
    assert datos.defectos == [], datos.defectos
    assert len([c for c in datos.controles if c.rol == "button"]) == 2


def test_la_imagen_dentro_de_un_control_con_nombre_no_cuenta():
    datos = informe("formulario-despues.yml")
    assert datos.imagenes_sin_nombre == []


def test_la_lista_de_envios_no_tiene_defectos():
    datos = informe("envios-lista.yml")
    assert datos.defectos == [], datos.defectos
    assert any(c.rol == "checkbox" for c in datos.controles)


def test_lee_el_nombre_de_una_linea_con_estados():
    texto = '- checkbox "Seguir BR-24077" [checked] [ref=e33]\n'
    control = analizar(texto).controles[0]
    assert control.rol == "checkbox"
    assert control.nombre == "Seguir BR-24077"
    assert control.referencia == "e33"


def test_ignora_las_lineas_de_texto_y_de_ruta():
    texto = "- text: Usuario\n- textbox \"Usuario\":\n  - /placeholder: 05/01/2026\n"
    datos = analizar(texto)
    assert [c.rol for c in datos.controles] == ["textbox"]


def test_avisa_de_las_referencias_y_de_la_falta_de_estado():
    datos = analizar('- button "Entrar" [ref=e11]\n')
    assert "e11" in informe_markdown(datos)
    assert any("región de estado" in aviso for aviso in datos.avisos)


def test_un_informe_sin_defectos_no_avaos():
    datos = analizar('- status "Recogida solicitada: REC-0001."\n')
    assert datos.defectos == []
    assert all("región de estado" not in aviso for aviso in datos.avisos)


def test_el_informe_se_puede_escribir(tmp_path):
    datos = informe("formulario-antes.yml")
    ruta = guardar(datos, tmp_path / "informe.md")
    assert ruta.exists()
    assert "## Defectos" in ruta.read_text(encoding="utf-8")
    assert '"defectos"' in a_json(datos)
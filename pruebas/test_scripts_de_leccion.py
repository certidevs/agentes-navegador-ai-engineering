"""Los scripts de lección que abren el portal con un navegador.

No llaman a ningún modelo: no gastan saldo. Hacen su trabajo al importarse, así
que las pruebas no los importan: los compilan y los ejecutan con `subprocess`
desde una copia temporal de su carpeta, con su `.puerto` escrito.
"""

from __future__ import annotations

import py_compile
import subprocess
import sys

import pytest

from conftest import RAIZ, carpeta_temporal, puerto_de

ROLES = RAIZ / "02-instantanea" / "03-roles"
LEGIBLE = RAIZ / "02-instantanea" / "05-pagina-legible"
PROGRAMAS = [ROLES / "prueba_roles.py", LEGIBLE / "prueba_legible.py"]


def test_los_programas_de_leccion_compilan(tmp_path):
    for programa in PROGRAMAS:
        py_compile.compile(
            str(programa), cfile=str(tmp_path / (programa.name + "c")), doraise=True
        )


def test_el_localizador_por_fila_encuentra_un_solo_boton(tmp_path, portal_fijo):
    copia = carpeta_temporal(tmp_path, ROLES, puerto_de(portal_fijo))
    resultado = subprocess.run(
        [sys.executable, str(copia / "prueba_roles.py")],
        cwd=str(copia),
        capture_output=True,
        text=True,
        timeout=300,
    )
    # La prueba exige dentro de la fila un único botón Solicitar y comprueba el
    # destino: si el localizador no fuera único, falla y devuelve 1.
    assert resultado.returncode == 0, resultado.stdout + resultado.stderr


@pytest.mark.parametrize("version,esperado", [("antes", 1), ("despues", 0)])
def test_la_prueba_de_los_arreglos_falla_en_la_version_con_defectos(
    tmp_path, portal, version, esperado
):
    copia = carpeta_temporal(tmp_path, LEGIBLE, puerto_de(portal))
    url = f"{portal}/recogidas/nueva?v={version}"
    resultado = subprocess.run(
        [sys.executable, str(copia / "prueba_legible.py"), url],
        cwd=str(copia),
        capture_output=True,
        text=True,
        timeout=300,
    )
    assert resultado.returncode == esperado, resultado.stdout
    if version == "antes":
        assert resultado.stdout.count("FALLA") == 4, resultado.stdout
    else:
        assert resultado.stdout.count("OK") == 4, resultado.stdout
"""Las prácticas: los enunciados fallan y sus soluciones pasan."""

from __future__ import annotations

import os
import subprocess
import sys

import pytest

from conftest import RAIZ

MODULOS = ["01-cuando-usar", "02-instantanea", "03-playwright-mcp",
"04-browser-use", "05-uso-ordenador",
           "06-seguridad", "07-fiabilidad"]


def practicas():
    """Todas las prácticas del repositorio, con su módulo."""
    encontradas = []
    for modulo in MODULOS:
        for practica in sorted((RAIZ / modulo / "practicas").glob("practica_*.py")):
            encontradas.append((modulo, practica))
    return encontradas


PAR = [(modulo, practica) for modulo, practica in practicas()]
ETIQUETAS = [f"{modulo}-{practica.name}" for modulo, practica in PAR]


def ejecutar(ruta, base):
    entorno = dict(os.environ, PORTAL_BASE=base)
    return subprocess.run(
        [sys.executable, str(ruta)],
        cwd=str(RAIZ),
        capture_output=True,
        text=True,
        env=entorno,
        timeout=300,
    )


def test_hay_practicas_en_cada_modulo():
    por_modulo = {modulo: 0 for modulo, _ in PAR}
    for modulo, _ in PAR:
        por_modulo[modulo] += 1
    for modulo, cuantas in por_modulo.items():
        assert 2 <= cuantas <= 3, f"{modulo} trae {cuantas} prácticas"
    for modulo, practica in PAR:
        solucion = practica.parent / "soluciones" / practica.name.replace(".py", "_resuelta.py")
        assert solucion.exists(), f"Falta la solución de {practica}"
        assert (practica.parent / "README.md").exists(), "Falta el README de las prácticas"


@pytest.mark.parametrize("modulo,practica", PAR, ids=ETIQUETAS)
def test_el_enunciado_falla_con_un_mensaje_claro(modulo, practica, portal):
    resultado = ejecutar(practica, portal)
    assert resultado.returncode != 0, "El enunciado no debería pasar las comprobaciones"
    assert "NotImplementedError" in resultado.stderr, resultado.stderr[-400:]


@pytest.mark.parametrize("modulo,practica", PAR, ids=ETIQUETAS)
def test_la_solucion_pasa(modulo, practica, portal):
    solucion = practica.parent / "soluciones" / practica.name.replace(".py", "_resuelta.py")
    resultado = ejecutar(solucion, portal)
    assert resultado.returncode == 0, resultado.stdout + resultado.stderr
    assert "Práctica superada" in resultado.stdout, resultado.stdout + resultado.stderr
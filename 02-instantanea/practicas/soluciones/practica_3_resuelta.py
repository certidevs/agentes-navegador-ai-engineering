"""Solución de la práctica 3: un localizador que funciona con cualquier fila.

    uv run python 02-instantanea/practicas/soluciones/practica_3_resuelta.py
"""

import re
import sys
from pathlib import Path

from playwright.sync_api import sync_playwright

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from practica_3 import BASE, CODIGOS, entrar  # noqa: E402


def boton_de(pagina, codigo):
    fila = pagina.get_by_role("row", name=re.compile(codigo))
    return fila.get_by_role("button", name="Solicitar")


if __name__ == "__main__":
    with sync_playwright() as playwright:
        navegador = playwright.chromium.launch(headless=True)
        pagina = navegador.new_page()
        pagina.set_default_timeout(5000)
        try:
            entrar(pagina)
            assert pagina.get_by_role("button", name="Solicitar").count() == 2

            for codigo in CODIGOS:
                pagina.goto(BASE + "/recogidas/lista")
                boton = boton_de(pagina, codigo)
                assert boton.count() == 1, f"{codigo} debería tener un solo botón"
                boton.click()
                assert f"envio={codigo}" in pagina.url, pagina.url

            print("Práctica superada: los dos botones llevan a su envío")
        finally:
            navegador.close()

"""Práctica 3: un localizador que funciona con cualquier fila.

La prueba de la lección busca la fila de BR-24077 con el código escrito a mano.
Aquí se generaliza: una función que, dado un código, devuelve el botón de su
fila, y una comprobación de que el localizador general no serviría.

Necesita el portal arrancado:

    uv run python datos/portal/servidor.py 8931

y después, desde la carpeta del repositorio:

    uv run python 02-instantanea/practicas/practica_3.py

La solución está en `soluciones/practica_3_resuelta.py`.
"""

import os

from playwright.sync_api import sync_playwright

BASE = os.environ.get("PORTAL_BASE", "http://127.0.0.1:8931")
CODIGOS = ["BR-24077", "BR-24102"]


def entrar(pagina):
    """Entra en la lista de devoluciones. Este paso ya está hecho."""
    pagina.goto(BASE + "/entrar")
    pagina.get_by_label("Usuario").fill("brujula")
    pagina.get_by_label("Contraseña").fill("prueba-brujula")
    pagina.get_by_role("button", name="Entrar").click()
    pagina.goto(BASE + "/recogidas/lista")


def boton_de(pagina, codigo):
    """El botón Solicitar de la fila de ese código.

    Busca la fila por el código y devuelve el botón de dentro. No uses el
    localizador general: encuentra dos botones y Playwright lo rechaza.
    """
    raise NotImplementedError


if __name__ == "__main__":
    with sync_playwright() as playwright:
        navegador = playwright.chromium.launch(headless=True)
        pagina = navegador.new_page()
        pagina.set_default_timeout(5000)
        try:
            entrar(pagina)
            assert pagina.get_by_role("button", name="Solicitar").count() == 2, (
                "La tabla debería tener dos botones Solicitar"
            )

            for codigo in CODIGOS:
                pagina.goto(BASE + "/recogidas/lista")
                boton = boton_de(pagina, codigo)
                assert boton.count() == 1, f"{codigo} debería tener un solo botón"
                boton.click()
                assert f"envio={codigo}" in pagina.url, pagina.url

            print("Práctica superada: los dos botones llevan a su envío")
        finally:
            navegador.close()
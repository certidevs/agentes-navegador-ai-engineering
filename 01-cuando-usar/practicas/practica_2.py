"""Práctica 2: mirar la lista de envíos con un script.

La lección usa un script para *escribir* en el portal. Aquí se usa para *leer*:
recorrer la ficha de cada envío y quedársi su estado, para poder comprobarlo
después contra lo que se espera. La entrada de prueba es `brujula` y
`prueba-brujula`, y la ficha de un envío está en `/envios/BR-24077`.

Necesita el portal arrancado:

    uv run python datos/portal/servidor.py 8931

y después, desde la carpeta del repositorio:

    uv run python 01-cuando-usar/practicas/practica_2.py

Rellena las funciones donde pone `raise NotImplementedError`. La solución está en
`soluciones/practica_2_resuelta.py`.
"""

import os

from playwright.sync_api import sync_playwright

BASE = os.environ.get("PORTAL_BASE", "http://127.0.0.1:8931")
ESPERADOS = {"BR-24077": "En reparto", "BR-24011": "Entregado", "BR-24102": "En tránsito, centro de Zaragoza"}


def entrar(pagina):
    """Entra en el portal con el usuario de pruebas. Este paso ya está hecho."""
    pagina.goto(BASE + "/entrar")
    pagina.get_by_label("Usuario").fill("brujula")
    pagina.get_by_label("Contraseña").fill("prueba-brujula")
    pagina.get_by_role("button", name="Entrar").click()


def consultar(pagina, codigo):
    """Abre la ficha del `codigo` y devuelve su estado, sin la palabra Estado.

    La ficha escribe `Estado: En reparto` en un párrafo. Devuelve solo
    `En reparto`, sin el dos puntos ni los espacios de alrededor.
    """
    raise NotImplementedError


def estados(pagina, codigos):
    """Un dict con el estado de cada código. Recorre la lista con `consultar`."""
    raise NotImplementedError


def discrepancias(obtenidos, esperados):
    """Los códigos donde lo leído no coincide con lo esperado.

    Devuelve una lista de textos, cada uno `"BR-XXXX: leí X y esperaba Y"`, en el
    orden en que llegan los códigos. Un código que no está en `esperados` se
    ignora. Si todo coincide, devuelve una lista vacía.
    """
    raise NotImplementedError


if __name__ == "__main__":
    with sync_playwright() as playwright:
        navegador = playwright.chromium.launch(headless=True)
        pagina = navegador.new_page()
        pagina.set_default_timeout(5000)
        try:
            entrar(pagina)
            leidos = estados(pagina, list(ESPERADOS))
            assert leidos == {
                "BR-24077": "En reparto",
                "BR-24011": "Entregado",
                "BR-24102": "Pendiente de revisión",
            }, leidos

            # Una espera equivocada a propósito, para ver el aviso.
            esperada = dict(ESPERADOS, **{"BR-24011": "Perdido"})
            malas = discrepancias(leidos, esperada)
            assert malas == ["BR-24011: leí Entregado y esperaba Perdido"], malas

            assert discrepancias(leidos, ESPERADOS) == [], "Con los estados correctos no hay fallo"
            assert discrepancias(leidos, leidos) == [], "Si comparas contigo mismo, no hay fallo"
            print("Práctica superada: leídos", len(leidos), "estados del portal")
        finally:
            navegador.close()
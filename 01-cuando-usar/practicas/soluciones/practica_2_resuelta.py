"""Solución de la práctica 2: mirar la lista de envíos con un script.

    uv run python 01-cuando-usar/practicas/soluciones/practica_2_resuelta.py
"""

import sys
from pathlib import Path

from playwright.sync_api import sync_playwright

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from practica_2 import BASE, ESPERADOS, entrar  # noqa: E402


def consultar(pagina, codigo):
    pagina.goto(f"{BASE}/envios/{codigo}")
    texto = pagina.get_by_role("main").get_by_text("Estado:").inner_text()
    return texto.split(":", 1)[1].strip()


def estados(pagina, codigos):
    return {codigo: consultar(pagina, codigo) for codigo in codigos}


def discrepancias(obtenidos, esperados):
    fallos = []
    for codigo, esperado in esperados.items():
        leido = obtenidos.get(codigo)
        if leido != esperado:
            fallos.append(f"{codigo}: leí {leido} y esperaba {esperado}")
    return fallos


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
                "BR-24102": "En tránsito, centro de Zaragoza",
            }, leidos

            esperada = dict(ESPERADOS, **{"BR-24011": "Perdido"})
            malas = discrepancias(leidos, esperada)
            assert malas == ["BR-24011: leí Entregado y esperaba Perdido"], malas

            assert discrepancias(leidos, ESPERADOS) == []
            assert discrepancias(leidos, leidos) == []
            print("Práctica superada: leídos", len(leidos), "estados del portal")
        finally:
            navegador.close()

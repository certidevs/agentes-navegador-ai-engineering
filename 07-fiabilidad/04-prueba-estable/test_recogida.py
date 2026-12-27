import json
import re
from pathlib import Path

import pytest
from playwright.sync_api import expect, sync_playwright

PUERTO = Path(".puerto").read_text(encoding="utf-8").strip()
BASE = f"http://127.0.0.1:{PUERTO}"
REGISTRO = Path("recogidas.jsonl")


def registros():
    if not REGISTRO.exists():
        return []
    return [
        json.loads(linea)
        for linea in REGISTRO.read_text(encoding="utf-8").splitlines()
    ]


@pytest.fixture
def pagina():
    with sync_playwright() as playwright:
        navegador = playwright.chromium.launch(headless=True)
        contexto = navegador.new_context()
        yield contexto.new_page()
        contexto.close()
        navegador.close()


def test_solicita_y_verifica_una_recogida(pagina):
    antes = len(registros())
    pagina.goto(f"{BASE}/entrar")
    pagina.get_by_role("button", name="Aceptar cookies").click()
    pagina.get_by_label("Usuario").fill("brujula")
    pagina.get_by_label("Contraseña").fill("prueba-brujula")
    pagina.get_by_role("button", name="Entrar").click()
    expect(
        pagina.get_by_role("heading", name="Panel de la tienda")
    ).to_be_visible()

    pagina.goto(f"{BASE}/recogidas/nueva?v=2")
    pagina.get_by_label("Fecha de recogida (dd/mm/aaaa)").fill("05/01/2026")
    pagina.get_by_label("Bultos").fill("2")
    pagina.get_by_label("Dirección de recogida").fill("Calle de prueba, Jaca")
    pagina.get_by_role("button", name="Pedir recogida").click()
    estado = pagina.get_by_role("status")
    expect(estado).to_have_text(
        re.compile(
            r"^Recogida solicitada: REC-\d{4}\. "
            r"Fecha de recogida: 05/01/2026, 2 bultos\.$"
        )
    )

    despues = registros()
    assert len(despues) == antes + 1
    assert despues[-1]["direccion"] == "Calle de prueba, Jaca"

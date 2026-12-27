import json
from pathlib import Path

from playwright.sync_api import Page, expect

PORTAL = "http://127.0.0.1:8933"
REGISTRO = Path("recogidas.jsonl")
DIRECCION = "Camino del Refugio 17, Jaca"


def recogidas():
    if not REGISTRO.exists():
        return []
    return [json.loads(x) for x in REGISTRO.read_text(encoding="utf-8").splitlines()]


def test_recogida(page: Page):
    antes = len(recogidas())

    page.goto(f"{PORTAL}/entrar")
    page.get_by_role("textbox", name="Usuario").fill("brujula")
    page.get_by_role("textbox", name="Contraseña").fill("prueba-brujula")
    page.get_by_role("button", name="Entrar").click()
    page.get_by_role("link", name="Nueva recogida").click()
    page.get_by_role("textbox", name="Fecha de recogida (dd/mm/aaaa)").fill("05/01/2026")
    page.get_by_role("spinbutton", name="Bultos").fill("2")
    page.get_by_role("textbox", name="Dirección de recogida").fill(DIRECCION)
    page.get_by_role("button", name="Solicitar recogida").click()

    expect(page.get_by_role("status")).to_contain_text("05/01/2026, 2 bultos")
    assert len(recogidas()) == antes + 1
    assert recogidas()[-1]["fecha"] == "2026-01-05"

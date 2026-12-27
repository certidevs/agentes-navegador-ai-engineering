from pathlib import Path

import pytest
from playwright.sync_api import expect

PUERTO = Path(".puerto").read_text(encoding="utf-8").strip()
BASE = f"http://127.0.0.1:{PUERTO}"


@pytest.mark.parametrize("numero", range(1, 21))
def test_recogida_en_sesion_aislada(page, numero):
    direccion = f"Almacén de prueba {numero:02d}, Jaca"
    page.goto(f"{BASE}/entrar")
    page.get_by_role("button", name="Aceptar cookies").click()
    page.get_by_label("Usuario").fill("brujula")
    page.get_by_label("Contraseña").fill("prueba-brujula")
    page.get_by_role("button", name="Entrar").click()
    expect(
        page.get_by_role("heading", name="Panel de la tienda")
    ).to_be_visible()
    page.goto(f"{BASE}/recogidas/nueva?v=2")
    page.get_by_label("Fecha de recogida (dd/mm/aaaa)").fill("05/01/2026")
    page.get_by_label("Bultos").fill("2")
    page.get_by_label("Dirección de recogida").fill(direccion)
    page.get_by_role("button", name="Pedir recogida").click()
    expect(page.get_by_role("status")).to_contain_text(
        "Recogida solicitada: REC-"
    )


from pathlib import Path

from playwright.sync_api import expect, sync_playwright

PUERTO = Path(".puerto").read_text(encoding="utf-8").strip()
BASE = f"http://127.0.0.1:{PUERTO}"

def test_localizador_obsoleto():
    with sync_playwright() as playwright:
        navegador = playwright.chromium.launch(headless=True)
        pagina = navegador.new_page()
        pagina.set_default_timeout(1000)
        try:
            pagina.goto(f"{BASE}/entrar")
            pagina.get_by_role("button", name="Aceptar cookies").click()
            pagina.get_by_label("Usuario").fill("brujula")
            pagina.get_by_label("Contraseña").fill("prueba-brujula")
            pagina.get_by_role("button", name="Entrar").click()
            expect(
                pagina.get_by_role("heading", name="Panel de la tienda")
            ).to_be_visible()
            pagina.goto(f"{BASE}/recogidas/nueva?v=2")
            pagina.get_by_role("button", name="Solicitar recogida").click()
        finally:
            navegador.close()

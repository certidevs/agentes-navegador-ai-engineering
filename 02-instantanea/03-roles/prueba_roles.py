import re
from playwright.sync_api import sync_playwright

base = "http://127.0.0.1:8931"
with sync_playwright() as playwright:
    navegador = playwright.chromium.launch(headless=True)
    try:
        pagina = navegador.new_page()
        pagina.goto(base + "/entrar")
        pagina.get_by_label("Usuario").fill("brujula")
        pagina.get_by_label("Contraseña").fill("prueba-brujula")
        pagina.get_by_role("button", name="Entrar").click()
        pagina.goto(base + "/recogidas/lista")
        assert pagina.get_by_role("button", name="Solicitar").count() == 2
        fila = pagina.get_by_role("row", name=re.compile("BR-24077"))
        boton = fila.get_by_role("button", name="Solicitar")
        assert boton.count() == 1
        boton.click()
        assert "envio=BR-24077" in pagina.url
    finally:
        navegador.close()

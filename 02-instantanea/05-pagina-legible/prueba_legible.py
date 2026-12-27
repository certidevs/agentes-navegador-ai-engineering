import sys

from playwright.sync_api import sync_playwright

url = sys.argv[1]

def ejecutar():
    with sync_playwright() as playwright:
        navegador = playwright.chromium.launch(headless=True)
        pagina = navegador.new_page()
        pagina.set_default_timeout(1500)
        base = url.split("/recogidas/nueva")[0]
        pagina.goto(base + "/entrar")
        pagina.get_by_label("Usuario").fill("brujula")
        pagina.get_by_label("Contraseña").fill("prueba-brujula")
        pagina.get_by_role("button", name="Entrar").click()

        def campo():
            pagina.goto(url)
            assert pagina.get_by_role("textbox", name="Dirección de recogida").count() == 1

        def boton():
            pagina.goto(url)
            assert pagina.get_by_role("button", name="Solicitar recogida").count() == 1

        def icono():
            pagina.goto(url)
            assert pagina.get_by_role("button", name="Añadir bulto").count() == 1

        def estado():
            pagina.goto(url)
            pagina.get_by_label("Fecha de recogida (dd/mm/aaaa)").fill("05/01/2026")
            pagina.get_by_label("Dirección de recogida").fill("Calle Mayor 1", timeout=1500)
            pagina.get_by_role("button", name="Solicitar recogida").click()
            assert pagina.get_by_role("status").count() == 1

        comprobaciones = [
            ("el campo de dirección tiene nombre", campo),
            ("el botón Solicitar recogida es un botón", boton),
            ("el icono tiene nombre", icono),
            ("el resultado lo anuncia una región de estado", estado),
        ]
        fallos = 0
        for nombre, comprobar in comprobaciones:
            try:
                comprobar()
                print("OK     ", nombre)
            except Exception:
                fallos += 1
                print("FALLA  ", nombre)
        navegador.close()
        return fallos

if __name__ == "__main__":
    raise SystemExit(1 if ejecutar() else 0)

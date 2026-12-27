from playwright.sync_api import Error, sync_playwright

from acotado import PORTAL, abrir

with sync_playwright() as p:
    navegador = p.chromium.launch()
    pagina = abrir(navegador)
    try:
        pagina.goto(f"{PORTAL}/salto", wait_until="domcontentloaded")
        print("Ha llegado a:", pagina.url, "-", pagina.title())
    except Error as error:
        print("Bloqueado:", error.message.split(" at ")[0])
    navegador.close()

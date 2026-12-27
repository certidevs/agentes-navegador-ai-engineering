from pathlib import Path

from playwright.sync_api import sync_playwright

PUERTO = Path(".puerto").read_text().strip() if Path(".puerto").exists() else "8931"
PORTAL = f"http://127.0.0.1:{PUERTO}"

with sync_playwright() as p:
    navegador = p.chromium.launch()
    contexto = navegador.new_context(storage_state="sesion.json")
    pagina = contexto.new_page()
    pagina.goto(f"{PORTAL}/recogidas/nueva")
    pagina.get_by_label("Fecha de recogida (dd/mm/aaaa)").fill("05/01/2026")
    pagina.get_by_label("Dirección de recogida").fill("Avenida de Goya 23, Zaragoza")
    pagina.get_by_role("button", name="Solicitar recogida").click()
    resultado = pagina.get_by_role("alert").or_(pagina.get_by_role("status"))
    print("Pedir una recogida:", resultado.inner_text())

    pagina.goto(f"{PORTAL}/panel")
    print("Antes de cerrar la sesión:", pagina.url)
    contexto.request.post(f"{PORTAL}/salir")
    copia = navegador.new_context(storage_state="sesion.json").new_page()
    copia.goto(f"{PORTAL}/panel")
    print("Con el mismo fichero, después:", copia.url)
    navegador.close()

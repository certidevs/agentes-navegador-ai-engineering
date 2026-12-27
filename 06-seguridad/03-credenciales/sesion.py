from pathlib import Path

from playwright.sync_api import sync_playwright

PUERTO = Path(".puerto").read_text().strip() if Path(".puerto").exists() else "8931"
PORTAL = f"http://127.0.0.1:{PUERTO}"
CLAVE = Path(".env.secrets").read_text().strip().split("=", 1)[1]

with sync_playwright() as p:
    navegador = p.chromium.launch()
    pagina = navegador.new_page()
    pagina.goto(f"{PORTAL}/entrar")
    pagina.get_by_label("Usuario").fill("agente")
    pagina.get_by_label("Contraseña").fill(CLAVE)
    pagina.get_by_role("button", name="Entrar").click()
    pagina.wait_for_url(f"{PORTAL}/panel")
    estado = pagina.context.storage_state(path="sesion.json")
    navegador.close()
print("Cookies guardadas:", [c["name"] for c in estado["cookies"]])
print("Almacenamiento local:", estado["origins"])
print("La clave está en sesion.json:", CLAVE in Path("sesion.json").read_text())

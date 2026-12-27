import shutil
import subprocess
from pathlib import Path

from playwright.sync_api import sync_playwright

PORTAL = "http://127.0.0.1:8933"
ESTADO = Path("..") / "sesion-prueba.json"  # fuera del repositorio


def crear_sesion():
    with sync_playwright() as p:
        navegador = p.chromium.launch()
        pagina = navegador.new_page()
        pagina.goto(f"{PORTAL}/entrar")
        pagina.get_by_label("Usuario").fill("brujula")
        pagina.get_by_label("Contraseña").fill("prueba-brujula")
        pagina.get_by_role("button", name="Entrar").click()
        pagina.wait_for_url("**/panel")
        pagina.context.storage_state(path=ESTADO)
        navegador.close()


def lanzar_agente():
    tarea = f"Abre {PORTAL}/panel y dime el título de la página."
    orden = [shutil.which("codex"), "exec", "--trust", "--ephemeral", tarea]
    r = subprocess.run(orden, stdin=subprocess.DEVNULL, capture_output=True,
                       encoding="utf-8")
    print(r.stdout.strip() if r.returncode == 0 else r.stderr[-2000:])


try:
    crear_sesion()
    lanzar_agente()
finally:
    ESTADO.unlink(missing_ok=True)
    shutil.rmtree(".playwright-mcp", ignore_errors=True)

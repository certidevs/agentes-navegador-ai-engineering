import time
from pathlib import Path

from playwright.sync_api import expect, sync_playwright

PUERTO = Path(".puerto").read_text(encoding="utf-8").strip()
BASE = f"http://127.0.0.1:{PUERTO}"


def ejecutar(demora):
    with sync_playwright() as playwright:
        navegador = playwright.chromium.launch(headless=True)
        pagina = navegador.new_page()
        pagina.add_init_script(f"""
            const fetchOriginal = window.fetch;
            window.fetch = (...args) =>
              new Promise(resolve => setTimeout(resolve, {demora * 1000}))
                .then(() => fetchOriginal(...args));
        """)
        pagina.goto(f"{BASE}/envios")
        pagina.get_by_label("Código de envío").fill("BR-24077")
        pagina.get_by_role("button", name="Consultar").click()
        pagina.wait_for_timeout(2000)
        estado = pagina.get_by_role("status")
        lectura = estado.inner_text()
        resumen = (
            lectura.removeprefix("BR-24077: ").split(".", 1)[0]
            if lectura
            else "vacío"
        )
        inicio = time.monotonic()
        expect(estado).to_contain_text("En reparto", timeout=6000)
        tardanza = time.monotonic() - inicio
        print(
            f"respuesta={demora}s | tras 2s={resumen} | "
            f"espera adicional={tardanza:.1f}s"
        )
        navegador.close()


for demora in (1, 4):
    ejecutar(demora)

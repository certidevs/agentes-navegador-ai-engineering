from pathlib import Path

from playwright.sync_api import sync_playwright

PUERTO = Path(".puerto").read_text(encoding="utf-8").strip()
BASE = f"http://127.0.0.1:{PUERTO}"
Path("trazas").mkdir(exist_ok=True)

with sync_playwright() as playwright:
    navegador = playwright.chromium.launch(headless=True)
    for numero, demora in enumerate((0.2, 4.0, 0.2, 4.0), start=1):
        contexto = navegador.new_context()
        contexto.tracing.start(screenshots=True, snapshots=True, sources=True)
        pagina = contexto.new_page()
        pagina.add_init_script(f"""
            const fetchOriginal = window.fetch;
            window.fetch = (...args) =>
              new Promise(resolve => setTimeout(resolve, {demora * 1000}))
                .then(() => fetchOriginal(...args));
        """)
        pagina.goto(f"{BASE}/envios")
        pagina.get_by_label("Código de envío").fill("BR-24077")
        pagina.get_by_role("button", name="Consultar").click()
        pagina.wait_for_timeout(1000)
        texto = pagina.get_by_role("status").inner_text()
        if "En reparto" in texto:
            print(f"caso {numero}: estado leído tras 1s")
            contexto.tracing.stop()
        else:
            ruta = f"trazas/fallo-{numero}.zip"
            print(f"caso {numero}: estado vacío; traza guardada en {ruta}")
            contexto.tracing.stop(path=ruta)
        contexto.close()
    navegador.close()

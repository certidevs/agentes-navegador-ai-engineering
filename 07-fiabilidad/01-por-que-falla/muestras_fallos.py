import asyncio
from pathlib import Path

from playwright.async_api import async_playwright, expect

PUERTO = Path(".puerto").read_text(encoding="utf-8").strip()
BASE = f"http://127.0.0.1:{PUERTO}"


async def respuesta_lenta(route):
    await asyncio.sleep(2.5)
    await route.continue_()


async def main():
    async with async_playwright() as playwright:
        navegador = await playwright.chromium.launch(headless=True)
        try:
            pagina = await navegador.new_page()
            await pagina.route("**/api/envios/BR-24077", respuesta_lenta)
            await pagina.goto(f"{BASE}/envios")
            await pagina.get_by_label("Código de envío").fill("BR-24077")
            await pagina.get_by_role("button", name="Consultar").click()
            estado = pagina.get_by_role("status")
            lectura = await estado.inner_text()
            print("Lectura inmediata:", repr(lectura))
            await expect(estado).to_contain_text("En reparto", timeout=6000)
            print("Lectura tras esperar el estado:", await estado.inner_text())
        finally:
            await navegador.close()


asyncio.run(main())

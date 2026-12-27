import asyncio
import os

os.environ["ANONYMIZED_TELEMETRY"] = "false"
os.environ["BROWSER_USE_LOGGING_LEVEL"] = "warning"

from browser_use import Agent, Browser, ChatOpenAI
from urllib.parse import urlsplit

BASE = os.environ.get("PORTAL_URL", "http://127.0.0.1:8931")
ORIGEN = urlsplit(BASE)


async def main():
    navegador = Browser(
        "chromium", headless=True, allowed_domains=[ORIGEN.netloc]
    )
    try:
        tarea = (
            f"Abre {BASE}/envios/BR-24077 y dime su estado. "
            "Si aparece el aviso de cookies, acéptalo primero."
        )
        agente = Agent(
            task=tarea,
            llm=ChatOpenAI(model="gpt-6-luna"),
            browser=navegador,
        )
        historial = await agente.run(max_steps=8)
        resultado = historial.final_result() or ""
        if "en reparto" not in resultado.casefold():
            raise RuntimeError("Browser Use no devolvió el estado esperado")
        print(f"Pasos ejecutados: {historial.number_of_steps()}")
        print(f"Resultado de Browser Use: {resultado}")
    finally:
        await navegador.stop()


asyncio.run(main())

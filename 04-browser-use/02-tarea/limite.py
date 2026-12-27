import logging
from pathlib import Path

from browser_use import Agent, Browser

logging.getLogger("browser_use").setLevel(logging.WARNING)
PAGINA = "http://127.0.0.1:8931"
TAREA = f"""Entra en {PAGINA}/entrar con <usuario> y <clave>. Pide una recogida de 1 bulto
en Av. Monte 14 para el 05/01/2026 y dime el mensaje de confirmación."""

for limites in ({"max_steps": 4}, {"timeout": 0.5}):
    navegador = Browser("chromium", headless=True, allowed_domains=["127.0.0.1:8931"])
    agente = Agent(TAREA, "openai:gpt-6-luna", browser=navegador, judge=False,
        sensitive_data={PAGINA: {"usuario": "brujula", "clave": "prueba-brujula"}},
        extend_system_message="Si falta un dato, no envíes nada y dilo.")
    r = agente.run_sync(**limites)
    print(limites, "status:", r.status, "success:", r.success, "pasos:", r.steps)
    print("  respuesta:", r.final_result())
    registro = Path("recogidas.jsonl")
    print("  en el servidor:", registro.exists() and "Av. Monte 14" in registro.read_text())

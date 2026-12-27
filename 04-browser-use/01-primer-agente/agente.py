from browser_use import Agent, Browser

PAGINA = "http://127.0.0.1:8931"
TAREA = f"""Entra en {PAGINA}/entrar con <usuario> y <clave>. Pide una recogida de 1 bulto
para el 05/01/2026 en Av. Monte 12 y dime el mensaje de confirmación."""
navegador = Browser("chromium", headless=True, allowed_domains=["127.0.0.1:8931"])
claves = {PAGINA: {"usuario": "brujula", "clave": "prueba-brujula"}}
agente = Agent(TAREA, "openai:gpt-6-luna", browser=navegador, sensitive_data=claves)
r = agente.run_sync(max_steps=20, timeout=180)
print(r.status, r.success, r.steps, f"{r.duration_s:.0f} s", f"{r.cost_usd:.4f} $")
print(r.final_result())

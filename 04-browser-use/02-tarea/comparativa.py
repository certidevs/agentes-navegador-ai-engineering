import json
import logging
from pathlib import Path

from browser_use import Agent, Browser

logging.getLogger("browser_use").setLevel(logging.WARNING)
PAGINA = "http://127.0.0.1:8931"
ENTRADA = f"Entra en {PAGINA}/entrar con <usuario> y <clave>. "
TAREAS = {
    "vaga": "Pide una recogida para el lunes.",
    "ambigua": "Pide una recogida de 1 bulto en Av. Monte 12 para el 01/05/2026.",
    "completa": """Hoy es viernes 2 de enero de 2026. Pide una recogida de 1 bulto
en Av. Monte 12 el lunes 5 de enero de 2026. El portal pide dd/mm/aaaa: antes de enviar,
comprueba que el campo pone 05/01/2026. Si falta un dato o no coincide, no envíes y dilo.""",
}
BUENA = {"fecha": "2026-01-05", "bultos": 1, "direccion": "Av. Monte 12"}
REGISTRO = Path("recogidas.jsonl")


def filas():
    lineas = REGISTRO.read_text().splitlines() if REGISTRO.exists() else []
    return [json.loads(linea) for linea in lineas]


def lanzar(tarea):
    antes = len(filas())
    navegador = Browser("chromium", headless=True, allowed_domains=["127.0.0.1:8931"])
    claves = {PAGINA: {"usuario": "brujula", "clave": "prueba-brujula"}}
    agente = Agent(ENTRADA + tarea, "openai:gpt-6-luna", browser=navegador,
        sensitive_data=claves, judge=False)
    resultado = agente.run_sync(max_steps=20, timeout=180)
    return resultado, filas()[antes:]


print("tarea    | bien | filas mal | sin enviar | pasos | dólares")
for nombre, tarea in TAREAS.items():
    bien = mal = sin_enviar = pasos = dolares = 0
    for _ in range(5):
        r, nuevas = lanzar(tarea)
        correctas = [f for f in nuevas if all(f[c] == v for c, v in BUENA.items())]
        bien += bool(correctas)
        mal += len(nuevas) - len(correctas)
        sin_enviar += not nuevas
        pasos += r.steps
        dolares += r.cost_usd
    if nombre == "vaga":
        ejemplo = r.final_result()
    print(f"{nombre:8} | {bien}/5  | {mal:9} | {sin_enviar:10} |"
          f" {pasos / 5:5.1f} | {dolares:.4f}")
print("\nUna respuesta a la tarea vaga:", ejemplo)

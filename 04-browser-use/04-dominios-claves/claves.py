import logging
import re

from browser_use import Agent, Browser

logging.getLogger("browser_use").setLevel(logging.ERROR)
PORTAL = "http://127.0.0.1:8931"
CLAVES = {PORTAL: {"usuario": "brujula", "clave": "prueba-brujula"}}


def entrar(tarea, **opciones):
    navegador = Browser("chromium", headless=True, allowed_domains=["127.0.0.1:8931"])
    agente = Agent(tarea + " y dime qué enlaces tiene el menú.", "openai:gpt-6-luna",
        browser=navegador, judge=False, **opciones)
    r = agente.run_sync(max_steps=10, timeout=120)
    print("  la contraseña está en los mensajes:", "prueba-brujula" in str(r.messages))
    codigo = " ".join(str(p.args) for m in r.messages for p in m.parts
                      if p.part_kind == "tool-call")
    print("  la contraseña está en su código:", "prueba-brujula" in codigo)
    print("  para teclear usó:", sorted(set(re.findall(r"type_(?:text|secret)", codigo))))


print("Contraseña escrita en la tarea")
entrar(f"Entra en {PORTAL}/entrar con brujula y prueba-brujula")
print("Contraseña por su nombre")
entrar(f"Entra en {PORTAL}/entrar con <usuario> y <clave>", sensitive_data=CLAVES)

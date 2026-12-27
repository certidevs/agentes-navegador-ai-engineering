import logging

from browser_use import Agent, Browser

from funciones import REGISTRO, pendientes, recogidas_de, tools

logging.getLogger("browser_use").setLevel(logging.WARNING)
PAGINA = "http://127.0.0.1:8931"


def contar():
    return len(REGISTRO.read_text().splitlines()) if REGISTRO.exists() else 0


def lanzar(cuantos):
    esperados = pendientes(cuantos)
    antes = contar()
    tarea = f"""Entra en {PAGINA}/entrar con <usuario> y <clave>.
Pide la recogida de los {cuantos} pedidos pendientes más antiguos, una por pedido: 1 bulto,
el 05/01/2026, con la dirección "Av. Monte 12, pedido NÚMERO".
Comprueba cada una con comprobar_recogida."""
    navegador = Browser("chromium", headless=True, allowed_domains=["127.0.0.1:8931"])
    claves = {PAGINA: {"usuario": "brujula", "clave": "prueba-brujula"}}
    agente = Agent(tarea, "openai:gpt-6-luna", browser=navegador, tools=tools,
        sensitive_data=claves, judge=False)
    r = agente.run_sync(max_steps=40, timeout=300)
    print("status:", r.status, "success:", r.success, "pasos:", r.steps)
    print("recogidas nuevas en el servidor:", contar() - antes)
    for pedido in esperados:
        print("  pedido", pedido, "->", [f["numero"] for f in recogidas_de(pedido)])


if __name__ == "__main__":
    lanzar(3)

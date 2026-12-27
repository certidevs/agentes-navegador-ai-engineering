from openai import OpenAI
from playwright.sync_api import sync_playwright

from agente import abrir_sesion, atender

with sync_playwright() as p:
    navegador = p.chromium.launch()
    respuesta, entrada = atender(OpenAI(), abrir_sesion(navegador))
    navegador.close()

for paso in entrada:
    if isinstance(paso, dict):
        etiqueta = paso.get("role") or paso["type"]
        print(f"[{etiqueta}]", paso.get("content") or paso["output"], sep="\n")
    elif paso.type == "function_call":
        print("[function_call]", paso.name, paso.arguments)

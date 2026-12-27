import logging
from pathlib import Path

from browser_use import Agent, Browser
from pydantic_ai import BinaryContent

logging.getLogger("browser_use").setLevel(logging.ERROR)
CUENTA = "http://127.0.0.1:8933/cuenta"
CLAVES = {"http://127.0.0.1:8933": {"usuario": "brujula", "clave": "prueba-brujula"}}

navegador = Browser("chromium", headless=True, allowed_domains=["127.0.0.1:8933"])
agente = Agent(f"Abre {CUENTA}, haz una captura de pantalla y dime el título.",
    "openai:gpt-6-luna", browser=navegador, sensitive_data=CLAVES, judge=False)
r = agente.run_sync(max_steps=8, timeout=120)

fotos = []
for parte in (p for m in r.messages for p in m.parts if p.part_kind == "tool-return"):
    if isinstance(parte.content, list):
        fotos += [t for t in parte.content if isinstance(t, BinaryContent)]
print("contraseña en el texto de los mensajes:", "prueba-brujula" in str(r.messages))
print("fotos que ha recibido el modelo:", len(fotos))
Path("vista.jpg").write_bytes(fotos[-1].data)

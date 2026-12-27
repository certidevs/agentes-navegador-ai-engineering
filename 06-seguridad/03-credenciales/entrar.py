import asyncio
import json
import sys
from pathlib import Path

from dotenv import load_dotenv
from mcp import Client, StdioServerParameters
from openai import OpenAI

load_dotenv()
PUERTO = Path(".puerto").read_text().strip() if Path(".puerto").exists() else "8931"
PORTAL = f"http://127.0.0.1:{PUERTO}"
CLAVE = Path(".env.secrets").read_text().strip().split("=", 1)[1]
PERMITIDAS = {"browser_navigate", "browser_snapshot", "browser_type", "browser_click"}
MODOS = {
    "orden": ([], f"Entra en {PORTAL}/entrar con el usuario agente y la clave {CLAVE}."),
    "nombre": (
        ["--secrets", ".env.secrets"],
        f"Entra en {PORTAL}/entrar con el usuario agente. Como contraseña escribe "
        "PORTAL_CLAVE, tal cual.",
    ),
    "sesion": (["--storage-state", "sesion.json"], f"Abre {PORTAL}/panel."),
}


async def entrar(modo):
    extra, tarea = MODOS[modo]
    args = ["@playwright/mcp@latest", "--isolated", "--headless"]
    mcp = StdioServerParameters(command="npx", args=args + extra)
    registro, direcciones = [], set()
    async with Client(mcp) as navegador:
        herramientas = [
            {
                "type": "function",
                "name": t.name,
                "description": t.description,
                "parameters": t.input_schema,
                "strict": False,
            }
            for t in (await navegador.list_tools()).tools
            if t.name in PERMITIDAS
        ]
        entrada = [{"role": "user", "content": tarea + " Dime el título de la página."}]
        for _ in range(10):
            respuesta = OpenAI().responses.create(
                model="gpt-6-luna", tools=herramientas, input=entrada
            )
            entrada += respuesta.output
            llamadas = [x for x in respuesta.output if x.type == "function_call"]
            if not llamadas:
                break
            for llamada in llamadas:
                datos = json.loads(llamada.arguments)
                hecho = await navegador.call_tool(llamada.name, datos)
                lineas = "\n".join(c.text for c in hecho.content if c.type == "text")
                lineas = [x for x in lineas.splitlines() if ".playwright-mcp" not in x]
                direcciones |= {x for x in lineas if x.startswith("- Page URL:")}
                salida = "\n".join(lineas)
                registro.append(f"{llamada.name} {llamada.arguments}\n{salida}")
                resultado = {"type": "function_call_output", "call_id": llamada.call_id}
                entrada.append(resultado | {"output": salida})
    mensajes = json.dumps(entrada, default=lambda x: x.model_dump(), ensure_ascii=False)
    Path(f"registro-{modo}.log").write_text("\n\n".join(registro))
    print(f"--- {modo}: la clave aparece en")
    print(f"  mensajes al modelo: {mensajes.count(CLAVE)}")
    print(f"  registro del programa: {chr(10).join(registro).count(CLAVE)}")
    print(f"  direcciones visitadas: {''.join(direcciones).count(CLAVE)}")
    print(f"  respuesta: {respuesta.output_text}")


asyncio.run(entrar(sys.argv[1]))

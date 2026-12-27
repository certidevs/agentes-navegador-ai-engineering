import asyncio

from dotenv import load_dotenv
from mcp import Client, StdioServerParameters
from openai import OpenAI

load_dotenv()

SERVIDOR = StdioServerParameters(
    command="npx",
    args=["-y", "@playwright/mcp@latest", "--browser", "chromium", "--headless"],
)


async def listar():
    async with Client(SERVIDOR) as cliente:
        return (await cliente.list_tools()).tools


herramientas = asyncio.run(listar())
funciones = [
    {"type": "function", "name": h.name, "description": h.description,
     "parameters": h.input_schema, "strict": False}
    for h in herramientas
]
api = OpenAI()
sin = api.responses.input_tokens.count(model="gpt-6-luna", input="Hola")
con = api.responses.input_tokens.count(model="gpt-6-luna", input="Hola", tools=funciones)
print(len(herramientas), "herramientas:")
print(" ".join(h.name.removeprefix("browser_") for h in herramientas))
print("Tokens de sus definiciones:", con.input_tokens - sin.input_tokens)

import asyncio
from pathlib import Path

from mcp import Client, StdioServerParameters

PUERTO = Path(".puerto").read_text().strip() if Path(".puerto").exists() else "8931"
URL = f"http://127.0.0.1:{PUERTO}/envios/BR-24077?access_token=token-de-pega-99"


async def ver(titulo, *opciones):
    args = ["@playwright/mcp@latest", "--isolated", "--headless"]
    mcp = StdioServerParameters(command="npx", args=args + list(opciones))
    async with Client(mcp) as navegador:
        hecho = await navegador.call_tool("browser_navigate", {"url": URL})
    lineas = hecho.content[0].text.splitlines()
    print(f"{titulo}:", next(x for x in lineas if "Page URL" in x).removeprefix("- "))


async def main():
    await ver("Sin tapar")
    await ver("Tapando", "--redact-url-params", "access_token")


asyncio.run(main())

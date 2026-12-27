import asyncio
import shutil
from pathlib import Path

from mcp import Client, StdioServerParameters

PORTAL = "http://127.0.0.1:8933"
SERVIDOR = StdioServerParameters(
    command="npx",
    args=["-y", "@playwright/mcp@latest", "--browser", "chromium", "--headless",
          "--user-data-dir", "../perfil-compartido"],
)


async def main():
    async with Client(SERVIDOR) as primero, Client(SERVIDOR) as segundo:
        for nombre, cliente in [("Primero", primero), ("Segundo", segundo)]:
            r = await cliente.call_tool("browser_navigate", {"url": f"{PORTAL}/entrar"})
            lineas = r.content[0].text.splitlines()
            linea = next(x for x in lineas if "Page Title:" in x or "Error:" in x)
            linea = linea.replace(str(Path("..").resolve()), "..")  # acorta la ruta
            print(f"{nombre}: {linea.lstrip('- ')}")


asyncio.run(main())
shutil.rmtree("../perfil-compartido", ignore_errors=True)

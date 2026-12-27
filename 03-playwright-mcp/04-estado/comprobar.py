import asyncio
import sys

from mcp import Client, StdioServerParameters

from sesiones import COMUN, PORTAL


async def titulo_del_panel(fichero):
    args = [*COMUN, "--isolated", "--storage-state", fichero]
    async with Client(StdioServerParameters(command="npx", args=args)) as cliente:
        r = await cliente.call_tool("browser_navigate", {"url": f"{PORTAL}/panel"})
    lineas = r.content[0].text.splitlines()
    return next(x.split(": ", 1)[1] for x in lineas if "Page Title:" in x)


async def main():
    for fichero in sys.argv[1:]:
        print(fichero, "->", await titulo_del_panel(fichero))


asyncio.run(main())

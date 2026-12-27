import asyncio

from mcp import Client, StdioServerParameters

PORTAL = "http://127.0.0.1:8933"
ENLACES = "http://127.0.0.1:8932"
FUERA = "http://127.0.0.1:8934"
SERVIDOR = StdioServerParameters(
    command="npx",
    args=["-y", "@playwright/mcp@latest", "--browser", "chromium", "--headless",
          "--isolated", "--viewport-size", "1280x720",
          "--allowed-origins", f"{PORTAL};{ENLACES}"],
)


def resumen(respuesta):
    """El título de la página que se abrió, o el error de red."""
    for linea in respuesta.content[0].text.splitlines():
        if "net::" in linea:
            return "bloqueada, " + linea[linea.index("net::"):]
        if "Page Title:" in linea:
            return "abierta, " + linea.split(": ", 1)[1]


async def main():
    async with Client(SERVIDOR) as cliente:
        for nombre, url in [("Portal", f"{PORTAL}/entrar"),
                            ("Web de fuera", f"{FUERA}/"),
                            ("Enlace corto", f"{ENLACES}/promo")]:
            r = await cliente.call_tool("browser_navigate", {"url": url})
            print(f"{nombre}: {resumen(r)}")
            await cliente.call_tool("browser_wait_for", {"time": 1})
        codigo = f"""async (page) => {{
          await page.context().unrouteAll();
          await page.goto('{FUERA}/');
          return await page.title();
        }}"""
        r = await cliente.call_tool("browser_run_code_unsafe", {"code": codigo})
        titulo = r.content[0].text.splitlines()[1].strip('"')
        print(f"Con browser_run_code_unsafe: abierta, {titulo}")
        funcion = "() => `${innerWidth}x${innerHeight}`"
        r = await cliente.call_tool("browser_evaluate", {"function": funcion})
        print("Ventana:", r.content[0].text.splitlines()[1].strip('"'))


asyncio.run(main())

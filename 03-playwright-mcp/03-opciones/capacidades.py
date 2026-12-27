import asyncio

from mcp import Client, StdioServerParameters


async def herramientas(*extra):
    servidor = StdioServerParameters(
        command="npx",
        args=["-y", "@playwright/mcp@latest", "--browser", "chromium", "--headless",
              *extra],
    )
    async with Client(servidor) as cliente:
        return [h.name for h in (await cliente.list_tools()).tools]


for extra in [(), ("--caps=testing",)]:
    nombres = asyncio.run(herramientas(*extra))
    print(" ".join(extra) or "Sin --caps", "->", len(nombres), "herramientas")
    for buscada in ["browser_verify_text_visible", "browser_run_code_unsafe"]:
        print(f"  {buscada}: {'sí' if buscada in nombres else 'no'}")

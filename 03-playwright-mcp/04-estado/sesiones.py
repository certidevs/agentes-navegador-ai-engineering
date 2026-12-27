import asyncio

from mcp import Client, StdioServerParameters

PORTAL = "http://127.0.0.1:8933"
COMUN = ["-y", "@playwright/mcp@latest", "--browser", "chromium", "--headless"]


async def primera_visita(cliente):
    """Acepta las cookies y entra con el usuario de prueba."""
    await cliente.call_tool("browser_navigate", {"url": f"{PORTAL}/entrar"})
    await cliente.call_tool("browser_click", {"target": "text=Aceptar cookies"})
    campos = [
        {"target": "#usuario", "name": "Usuario", "type": "textbox", "value": "brujula"},
        {"target": "#clave", "name": "Clave", "type": "textbox", "value": "prueba-brujula"},
    ]
    await cliente.call_tool("browser_fill_form", {"fields": campos})
    await cliente.call_tool("browser_click", {"target": "form[action='/entrar'] button"})


async def segunda_visita(cliente):
    """Vuelve a /panel: qué página sale y si sigue el aviso de cookies."""
    await cliente.call_tool("browser_navigate", {"url": f"{PORTAL}/panel"})
    funcion = ("() => document.title.split(' · ')[0] + '|'"
               " + !!document.querySelector('.cookies')")
    r = await cliente.call_tool("browser_evaluate", {"function": funcion})
    titulo, aviso = r.content[0].text.splitlines()[1].strip('"').split("|")
    return titulo, "sí" if aviso == "true" else "no"


async def probar(nombre, *perfil):
    servidor = StdioServerParameters(command="npx", args=[*COMUN, *perfil])
    async with Client(servidor) as cliente:
        await primera_visita(cliente)
    async with Client(servidor) as cliente:
        titulo, aviso = await segunda_visita(cliente)
    print(f"{nombre}: sale {titulo!r} y el aviso de cookies: {aviso}")


async def main():
    await probar("Perfil persistente", "--user-data-dir", "perfil-portal")
    await probar("Perfil aislado", "--isolated")


if __name__ == "__main__":
    asyncio.run(main())

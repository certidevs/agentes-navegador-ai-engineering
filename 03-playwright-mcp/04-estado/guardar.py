import asyncio
import shutil
from pathlib import Path

from mcp import Client, StdioServerParameters

from sesiones import COMUN, primera_visita

DESTINO = Path("..") / "sesion-portal.json"  # fuera del repositorio


async def main():
    args = [*COMUN, "--isolated", "--caps=storage"]
    async with Client(StdioServerParameters(command="npx", args=args)) as cliente:
        await primera_visita(cliente)
        vista = "() => localStorage.setItem('vista', 'compacta')"
        await cliente.call_tool("browser_evaluate", {"function": vista})
        await cliente.call_tool("browser_storage_state", {"filename": "sesion.json"})
    shutil.move("sesion.json", DESTINO)
    DESTINO.chmod(0o600)
    print("Sesión guardada en", DESTINO)


asyncio.run(main())

"""Montar y revisar la configuración del servidor de Playwright MCP.

Sirve para llevar a tu proyecto la misma declaración del servidor, con sus
advertencias antes de ejecutar nada: qué se pide de más, qué se contradice y
qué herramienta peligrosa sigue activa.

    uv run python 03-playwright-mcp/plantillas/config_mcp.py

No llama a la red ni a un modelo.
"""

from __future__ import annotations

import json
from dataclasses import dataclass, field

# Herramientas que ejecutan código en el proceso del servidor: quítalas salvo
# que las uses y lo sepas.
PELIGROSAS = ("browser_run_code_unsafe",)
# Opciones que se contradicen o que se olvidan de pedir.
CONTRADICEN = (("--isolated", "--user-data-dir"), ("--isolated", "--storage-state"))
# Opciones que casi siempre piden una capacidad que no se ha pedido.
SIN_PEDIR = (("--storage-state", "storage"),)


@dataclass
class Configuracion:
    """Lo que se le pide al servidor al arrancarlo."""

    navegador: str = "chromium"
    headless: bool = True
    aislado: bool = True
    perfil: str | None = None
    sesion: str | None = None
    viewport: str | None = None
    origenes: list[str] = field(default_factory=list)
    capacidades: list[str] = field(default_factory=list)
    desactivadas: list[str] = field(default_factory=list)
    comando: str = "npx"
    paquete: str = "-y"
    version: str = "@playwright/mcp@latest"


def argumentos(config: Configuracion) -> list[str]:
    """La lista de argumentos, en el orden que los espera el servidor."""
    args = [config.paquete, config.version, "--browser", config.navegador]
    if config.headless:
        args.append("--headless")
    if config.aislado:
        args.append("--isolated")
    if config.perfil:
        args += ["--user-data-dir", config.perfil]
    if config.sesion:
        args += ["--storage-state", config.sesion]
    if config.viewport:
        args += ["--viewport-size", config.viewport]
    if config.origenes:
        args += ["--allowed-origins", ";".join(config.origenes)]
    for capacidad in config.capacidades:
        args.append(f"--caps={capacidad}")
    return args


def a_json(config: Configuracion, entorno: dict[str, str] | None = None) -> dict:
    """El fichero mcp.json, tal cual lo esperan los clientes."""
    servidor = {
        "type": "stdio",
        "command": config.comando,
        "args": argumentos(config),
        "env": entorno or {},
    }
    return {"mcpServers": {"playwright": servidor}}


def a_toml(config: Configuracion, desactivadas: list[str] | None = None) -> str:
    """El bloque config.toml, con las herramientas que quitas."""
    quitadas = list(config.desactivadas) + list(desactivadas or [])
    lineas = [
        "[mcp_servers.playwright]",
        f"command = {json.dumps(config.comando)}",
        f"args = {json.dumps(argumentos(config))}",
    ]
    if quitadas:
        lineas.append(f"disabled_tools = {json.dumps(quitadas)}")
    return "\n".join(lineas) + "\n"


def revisar(config: Configuracion, nombres: list[str] = ()) -> list[str]:
    """Los avisos de la configuración, en el orden en que importan."""
    avisos = []
    args = argumentos(config)
    for una, otra in CONTRADICEN:
        if una in args and otra in args:
            avisos.append(f"{una} y {otra} no se llevan: elige una")
    for opcion, capacidad in SIN_PEDIR:
        if opcion in args and capacidad not in config.capacidades:
            avisos.append(f"{opcion} suele pedir --caps={capacidad}")
    if config.perfil:
        avisos.append("un perfil en disco lo usa una instancia a la vez")
    if not config.origenes:
        avisos.append("sin --allowed-origins el servidor navega a cualquier sitio")
    vivas = [h for h in PELIGROSAS if not config.desactivadas and h in (nombres or [])]
    for herramienta in vivas:
        avisos.append(f"{herramienta} está activa: ejecuta código en el servidor")
    return avisos


def main() -> None:
    """Un ejemplo de configuración y sus avisos."""
    config = Configuracion(
        viewport="1280x720",
        origenes=["http://127.0.0.1:8931"],
        capacidades=["storage"],
        sesion="datos/sesion-portal.json",
    )
    print(json.dumps(a_json(config), indent=2, ensure_ascii=False))
    print(a_toml(config, desactivadas=list(PELIGROSAS)))
    for aviso in revisar(config, nombres=list(PELIGROSAS)):
        print("Aviso:", aviso)


if __name__ == "__main__":
    main()

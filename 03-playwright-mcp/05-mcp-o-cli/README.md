# Servidor MCP o CLI con skill, medida

Cada vía tiene su carpeta, con su configuración: `con-mcp/.codex/config.toml`
para el servidor, sin terminal para el agente, y `con-cli/.codex/config.toml`
con `con-cli/.codex/rules/playwright.rules` y `con-cli/.playwright/cli.config.json`
para la CLI de Playwright. `medir.py` lanza la misma recogida por las dos vías,
tres veces cada una, y compara segundos, llamadas al modelo, tokens de entrada
y coste.

Necesita el agente de código instalado, la CLI de Playwright con su skill
(`cd con-cli && playwright-cli install --skills=agents`), `jq` y el portal
arrancado en el 8933 (`uv run python datos/portal/servidor.py 8933`).
**Es el que más saldo gasta del módulo**: seis ejecuciones de un agente que
navega. La explicación está en la lección del curso.
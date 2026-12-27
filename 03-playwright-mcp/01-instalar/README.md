# Instalar el servidor de Playwright MCP

`.codex/config.toml`: la declaración del servidor para tu agente de código, tal
como la escribe la lección. `herramientas.py` se conecta al servidor, lista sus
herramientas y mide cuántos tokens de más ocupan sus definiciones en el prompt.

Antes instala el navegador de pruebas
(`npx -y @playwright/mcp@latest install-browser chrome-for-testing`), arranca el
portal en el 8933 (`uv run python datos/portal/servidor.py 8933`) y guarda tu
clave en `.env`. Casi no gasta saldo. La explicación está en la lección del
curso.
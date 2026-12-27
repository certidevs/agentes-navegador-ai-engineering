# Módulo 3. Playwright MCP

Conectar un agente de código al navegador por el servidor MCP: instalarlo,
elegir sus opciones, guardar la sesión y comprobar que la tarea funcionó.

| Lección | Carpeta | Qué lleva |
|---|---|---|
| Instalar el servidor y declararlo en el proyecto | [`01-instalar`](01-instalar/) | `.codex/config.toml` y `herramientas.py` |
| La primera tarea al agente | [`02-primera-tarea`](02-primera-tarea/) | `recorrido.sh`, `test_recogida.py` y `.codex/config.toml` |
| Las opciones del servidor, una a una | [`03-opciones`](03-opciones/) | `salidas.py`, `limites.py` y `capacidades.py` |
| Cerrar y volver: el estado entre dos conexiones | [`04-estado`](04-estado/) | `sesiones.py`, `guardar.py` y `comprobar.py` |
| Servidor MCP o CLI con skill | [`05-mcp-o-cli`](05-mcp-o-cli/) | `medir.py`, `con-mcp/` y `con-cli/` |
| Aislar la sesión de cada agente | [`06-aislar-sesion`](06-aislar-sesion/) | `dos_agentes.py`, `compartir.py` y `sesion_prueba.py` |

Antes de ejecutar nada, desde la carpeta del repositorio:

```bash
uv sync
uv run python datos/descargar.py
uv run python datos/portal/servidor.py 8933
uv run playwright install chromium
```

Deja la última orden del portal en otra terminal: el módulo trabaja en el 8933.
El navegador del servidor es el de Playwright, no el de tu equipo: se baja una
vez con `npx -y @playwright/mcp@latest install-browser chrome-for-testing`. Las
lecciones también usan el agente de código desde la terminal y, en una, la CLI
de Playwright; la explicación de cada paso está en la lección del curso.

Además de las lecciones, esta carpeta tiene tres extras:

- [`chuleta.md`](chuleta.md): las opciones del servidor, sus herramientas y las
  órdenes de `jq` para leer un recorrido, en tabla.
- [`plantillas/config_mcp.py`](plantillas/config_mcp.py): monta la declaración
  del servidor para tu proyecto y avisa de lo que se contradice o se olvida,
  listo para llevar, con sus pruebas en
  [`pruebas/test_config_mcp.py`](../pruebas/test_config_mcp.py).
- [`practicas/`](practicas/): tres prácticas nuevas, con su solución en
  `practicas/soluciones/`. El detalle está en
  [`practicas/README.md`](practicas/README.md).

Cuánto cuesta ejecutar este módulo: casi nada. `05-mcp-o-cli/medir.py` es el
único que gasta saldo de verdad, seis ejecuciones de un agente que navega.
`06-aislar-sesion/dos_agentes.py` y `06-aislar-sesion/sesion_prueba.py` gastan
una tarea corta cada uno. Los demás scripts solo hablan con el servidor y con el
portal: no cuestan nada.

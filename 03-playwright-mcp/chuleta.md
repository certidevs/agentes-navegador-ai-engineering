# Chuleta del módulo 3: Playwright MCP

La sintaxis que aparece en las lecciones, en tabla. La explicación está en la
lección del curso.

## Arrancar el servidor

| Orden o clave | Qué hace |
|---|---|
| `npx -y @playwright/mcp@latest` | El servidor por entrada estándar |
| `--browser chromium` | Qué navegador usa |
| `--headless` | Sin ventana |
| `--isolated` | El perfil vive en memoria y se pierde al cerrar |
| `--user-data-dir ruta` | Perfil en disco: lo usa una instancia a la vez |
| `--storage-state fichero.json` | Carga cookies y almacenamiento local de un fichero |
| `--caps=testing` | Añade las herramientas de comprobación |
| `--caps=storage` | Añade las herramientas de cookies y almacenamiento |
| `--viewport-size 1280x720` | El tamaño de la ventana |
| `--allowed-origins url1;url2` | Solo navega a esos orígenes; no es una barrera |
| `install-browser chrome-for-testing` | Baja el navegador del servidor |

## Herramientas que se usan en el módulo

| Herramienta | Argumentos | Qué devuelve |
|---|---|---|
| `browser_navigate` | `url` | Título y estructura de la página |
| `browser_click` | `target` | La página después del clic |
| `browser_fill_form` | `fields`: `target`, `name`, `type`, `value` | La página después de rellenar |
| `browser_snapshot` | ninguno | Rol, nombre y referencia de cada elemento |
| `browser_evaluate` | `function`: una expresión JavaScript | El valor devuelto |
| `browser_wait_for` | `time` en segundos, o `text` | La página al terminar |
| `browser_storage_state` | `filename` | El fichero con cookies y almacenamiento |
| `browser_verify_text_visible` | `text`; hace falta `--caps=testing` | Si el texto se ve |
| `browser_run_code_unsafe` | `code`; ejecuta código en el servidor | Lo que devuelva el código |

## Leer el recorrido del agente

| Orden | Qué saca |
|---|---|
| `jq -r 'select(.type=="item.completed" and .item.type=="mcp_tool_call") \| .item.tool'` | Las herramientas usadas |
| `jq -c 'select(.item.tool=="browser_fill_form") \| .item.arguments.fields[]'` | Con qué rellenó cada campo |
| `jq -r 'select(.item.phase=="final_answer") \| .item.text'` | Lo que respondió al final |
| `jq -r '.item.result.content[]?.text'` | Lo que devolvió cada herramienta |

## Declarar el servidor

| Fichero | Forma |
|---|---|
| `mcp.json` | `{"mcpServers": {"playwright": {"command": ..., "args": [...]}}}` |
| `config.toml` | `[mcp_servers.playwright]` con `command` y `args` |
| `--secrets fichero` | Claves que el agente menciona por su nombre |
| `--redact-url-params nombre` | Tapa ese parámetro en las direcciones |

## Comprobar que la tarea funcionó

| Qué mirar | Por qué |
|---|---|
| El texto que la propia página escribe | Es el único que no depende del agente |
| `recogidas.jsonl` del portal | La prueba de que el servidor guardó algo |
| Las llamadas a `browser_fill_form` | Con qué valores se rellenan de verdad |
| La respuesta final del agente | No prueba nada por sí sola |

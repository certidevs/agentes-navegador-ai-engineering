# Plantillas del módulo 3

Piezas listas para llevarse a un proyecto propio, no parte de la lección.

| Pieza | Qué es |
|---|---|
| `config_mcp.py` | Monta la declaración del servidor de Playwright MCP y avisa de lo que se contradice o se olvida |

Su prueba está en
[`pruebas/test_config_mcp.py`](../../pruebas/test_config_mcp.py) y no usa la
red: revisa la configuración que le pasas. Para ver un ejemplo:

```bash
uv run python 03-playwright-mcp/plantillas/config_mcp.py
```

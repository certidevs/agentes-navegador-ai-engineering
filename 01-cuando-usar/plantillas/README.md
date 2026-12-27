# Plantillas del módulo 1

Piezas listas para llevarse a un proyecto propio, no parte de la lección.

| Pieza | Qué es |
|---|---|
| `cliente_portal.py` | Un cliente HTTP con reintentos, tiempo de espera y registro |

Las pruebas están en
[`pruebas/test_cliente_portal.py`](../../pruebas/test_cliente_portal.py) y no
usan la red: inyectan un transporte falso. Para probarlo contra el portal
arrancado:

```bash
uv run python 01-cuando-usar/plantillas/cliente_portal.py
```

# Plantillas del módulo 2

Piezas listas para llevarse a un proyecto propio, no parte de la lección.

| Pieza | Qué es |
|---|---|
| `auditor_instantanea.py` | Un auditor que lee una instantánea y escribe un informe |

Las pruebas están en
[`pruebas/test_auditor_instantanea.py`](../../pruebas/test_auditor_instantanea.py)
y leen las instantáneas guardadas en `pruebas/datos/`. Para pasarlo por una
página del portal arrancado, entra antes con `brujula`, si no el portal te
devuelve a la página de entrada y no ves el formulario:

```bash
playwright-cli open http://127.0.0.1:8931/entrar
playwright-cli fill "#usuario" brujula
playwright-cli fill "#clave" prueba-brujula
playwright-cli click "form[action='/entrar'] button"
playwright-cli goto "http://127.0.0.1:8931/recogidas/nueva?v=antes"
playwright-cli snapshot --filename=antes.yml
uv run python 02-instantanea/plantillas/auditor_instantanea.py antes.yml
```

Sale con 1 si encuentra defectos, así que se puede meter en un flujo de
comprobación.

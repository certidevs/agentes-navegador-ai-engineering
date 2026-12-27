# Plantillas del módulo 4

Piezas listas para llevarse a un proyecto propio, no parte de la lección.

| Pieza | Qué es |
|---|---|
| `evaluar_agente.py` | Mide una tarea de agente en varias ejecuciones y escribe su informe en markdown |

Su prueba está en
[`pruebas/test_evaluar_agente.py`](../../pruebas/test_evaluar_agente.py) y no
llama a un modelo: le pasas los intentos ya medidos. Para ver un informe de
ejemplo:

```bash
uv run python 04-browser-use/plantillas/evaluar_agente.py
```

# Módulo 4. Browser Use

Un agente de navegador escrito en Python: la tarea, las funciones que puede
llamar, las claves atadas a su origen y una salida con tipo que se puede
comprobar.

| Lección | Carpeta | Qué lleva |
|---|---|---|
| El primer agente de navegador | [`01-primer-agente`](01-primer-agente/) | `agente.py` y `primer-agente.ipynb` |
| Escribir la tarea | [`02-tarea`](02-tarea/) | `comparativa.py` y `limite.py` |
| Funciones que el modelo puede llamar | [`03-acciones`](03-acciones/) | `funciones.py`, `ver.py`, `acciones.py`, `tope.py` y `tope_total.py` |
| Dominios permitidos y claves | [`04-dominios-claves`](04-dominios-claves/) | `paginas.py`, `claves.py`, `dominios.py` y `foto.py` |
| Una salida con tipo | [`05-salida`](05-salida/) | `lote.py`, `arreglo.py` y `revisar.py` |

Antes de ejecutar nada, desde la carpeta del repositorio:

```bash
uv sync
uv run python datos/descargar.py
uv run python datos/portal/servidor.py 8931
uv run playwright install chromium
```

Deja la última orden en otra terminal. La lección de dominios arranca además sus
páginas de prueba con `paginas.py`. La explicación de cada paso está en la
lección del curso.

Además de las lecciones, esta carpeta tiene tres extras:

- [`chuleta.md`](chuleta.md): cómo se arranca un agente, qué devuelve y cómo se
  escriben sus funciones, en tabla.
- [`plantillas/evaluar_agente.py`](plantillas/evaluar_agente.py): un evaluador
  que toma los intentos ya medidos, calcula las tasas y escribe el informe en
  markdown, listo para llevar, con sus pruebas en
  [`pruebas/test_evaluar_agente.py`](../pruebas/test_evaluar_agente.py).
- [`practicas/`](practicas/): tres prácticas nuevas, con su solución en
  `practicas/soluciones/`. El detalle está en
  [`practicas/README.md`](practicas/README.md).

Cuánto cuesta ejecutar este módulo: es el que más gasta. `02-tarea/comparativa.py`
lanza quince tareas de agente y `05-salida/lote.py` otras diez con un juez, más
una en `arreglo.py`. Las que no cuestan nada son `03-acciones/ver.py`,
`04-dominios-claves/dominios.py` y `05-salida/revisar.py`.

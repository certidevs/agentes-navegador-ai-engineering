# Módulo 7. Fiabilidad

Saber por qué falla una tarea de navegador, medirlo y dejar pruebas que se
repiten sin dar resultados distintos cada vez.

| Lección | Carpeta | Qué lleva |
|---|---|---|
| Por qué falla: el síntoma y la causa | [`01-por-que-falla`](01-por-que-falla/) | `agente.py` y `muestras_fallos.py` |
| Esperas: la pausa contra el estado | [`02-esperas`](02-esperas/) | `muestras_esperas.py` |
| Medir: guardar cada intento | [`03-medir`](03-medir/) | `medir.py`, `analizar.py` y `mostrar_medicion.py` |
| Una prueba estable | [`04-prueba-estable`](04-prueba-estable/) | `test_recogida.py`, `test_mutante.py`, `demo_pruebas.py` y `prueba-estable.ipynb` |
| Una prueba repetible | [`05-prueba-repetible`](05-prueba-repetible/) | `test_repetible.py`, `comprobar_registro.py` y `diagnosticar.py` |

Antes de ejecutar nada, desde la carpeta del repositorio:

```bash
uv sync
uv run python datos/descargar.py
uv run python datos/portal/servidor.py 8931
uv run playwright install chromium
```

Las pruebas de los módulos 4 y 5 necesitan además `pytest-playwright`, y la de
ejecuciones paralelas `pytest-xdist`: `uv add pytest-playwright pytest-xdist`.
La explicación de cada paso está en la lección del curso.

Además de las lecciones, esta carpeta tiene tres extras:

- [`chuleta.md`](chuleta.md): las esperas, los localizadores y las consultas a
  las mediciones, en tabla.
- [`plantillas/diagnostico.py`](plantillas/diagnostico.py): un diagnóstico que
  clasifica la causa de un fallo a partir de sus pasos anotados y escribe el
  parte en tabla, listo para llevar, con sus pruebas en
  [`pruebas/test_diagnostico.py`](../pruebas/test_diagnostico.py).
- [`practicas/`](practicas/): tres prácticas nuevas, con su solución en
  `practicas/soluciones/`. El detalle está en
  [`practicas/README.md`](practicas/README.md).

Cuánto cuesta ejecutar este módulo: `03-medir/medir.py` es el que más gasta,
cuarenta tareas de agente, y `01-por-que-falla/agente.py` veinte. El resto no
llama a un modelo: no cuesta nada.

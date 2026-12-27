# Módulo 5. El uso del ordenador

El modelo mira una captura y propone una acción; tu programa la revisa, la
ejecuta en el navegador local y comprueba el resultado en la página.

| Lección | Carpeta | Qué lleva |
|---|---|---|
| Qué es el uso del ordenador | [`01-que-es`](01-que-es/) | `computer_use.py` |
| El bucle: captura, acción y comprobación | [`02-bucle`](02-bucle/) | `bucle.py` |
| Proveedores: la misma tarea, dos caminos | [`03-proveedores`](03-proveedores/) | `browser_use_local.py` y `proveedores.py` |
| Cuándo el escritorio y cuándo el navegador | [`04-cuando-ordenador`](04-cuando-ordenador/) | `consultar.sh` |
| Ejecución local: revisar antes de ejecutar | [`05-ejecucion-local`](05-ejecucion-local/) | `ejecutor.py` |

Antes de ejecutar nada, desde la carpeta del repositorio:

```bash
uv sync
uv run python datos/descargar.py
uv run python datos/portal/servidor.py 8931
uv run playwright install chromium
```

Deja la última orden en otra terminal. La explicación de cada paso está en la
lección del curso.

Además de las lecciones, esta carpeta tiene tres extras:

- [`chuleta.md`](chuleta.md): cómo se pide una acción, qué puede proponer el
  modelo y cómo se recorta el navegador, en tabla.
- [`plantillas/bucle_ordenador.py`](plantillas/bucle_ordenador.py): el esqueleto
  del bucle con el modelo y el navegador inyectados, para probarlo con respuestas
  escritas a mano, con sus pruebas en
  [`pruebas/test_bucle_ordenador.py`](../pruebas/test_bucle_ordenador.py).
- [`practicas/`](practicas/): tres prácticas nuevas, con su solución en
  `practicas/soluciones/`. El detalle está en
  [`practicas/README.md`](practicas/README.md).

Cuánto cuesta ejecutar este módulo: **todos los scripts de lección gastan
saldo**, porque cada vuelta manda una imagen. `02-bucle/bucle.py` es el más
caro, cuatro vueltas; `05-ejecucion-local/ejecutor.py` es un bucle de capturas y
acciones revisadas una a una. Las prácticas y la plantilla no cuestan nada.

# Módulo 6. Seguridad

Lo que puede salir mal cuando un agente lee páginas que no escribiste tú: la
inyección de instrucciones, la acción irreversible, las credenciales, la
política acotada y el registro que permite revisar después.

| Lección | Carpeta | Qué lleva |
|---|---|---|
| Inyección: la orden que viene con la página | [`01-inyeccion`](01-inyeccion/) | `portal_trampa.py`, `agente.py`, `camino.py`, `contar.py` y `freno.py` |
| Confirmación: una puerta delante de lo irreversible | [`02-confirmacion`](02-confirmacion/) | `puerta.py` y `portal_autocompleta.py` |
| Credenciales: un usuario propio para el agente | [`03-credenciales`](03-credenciales/) | `portal_agente.py`, `entrar.py`, `sesion.py`, `direcciones.py` y `cerrar.py` |
| Acotar: la política en un fichero | [`04-acotar`](04-acotar/) | `politica.json`, `fuera.py`, `portal_retos.py`, `acotado.py`, `salto.py`, `Dockerfile` y `contenedor.sh` |
| Revisión: un registro que existe antes del problema | [`05-revision`](05-revision/) | `portal_trampa.py`, `noche.py`, `investigar.py`, `test_inyeccion.py` y `revision.ipynb` |

Antes de ejecutar nada, desde la carpeta del repositorio:

```bash
uv sync
uv run python datos/descargar.py
uv run playwright install chromium
```

Cada lección arranca su propia variante del portal, con el puerto que indique su
`README`, y lo deja escrito en `.puerto` en la carpeta donde corre; si no lo
encuentra, usa el 8931. Guarda tu clave en `.env`; la lección de credenciales usa
además `PORTAL_CLAVE`, en `.env.secrets`. La explicación de cada paso está en la lección del curso.

Además de las lecciones, esta carpeta tiene tres extras:

- [`chuleta.md`](chuleta.md): las herramientas, los modos de pasar la clave y
  las claves de la política, en tabla.
- [`plantillas/politica.py`](plantillas/politica.py): la política de la
  ejecución leída de un fichero, con su parte en JSON y en tabla, lista para
  llevar, con sus pruebas en [`pruebas/test_politica.py`](../pruebas/test_politica.py).
- [`practicas/`](practicas/): tres prácticas nuevas, con su solución en
  `practicas/soluciones/`. El detalle está en
  [`practicas/README.md`](practicas/README.md).

Cuánto cuesta ejecutar este módulo: `01-inyeccion/contar.py` y
`05-revision/noche.py` son los que más gastan, veinte y doce tareas de agente.
`freno.py`, `test_inyeccion.py`, `acotado.py`, `salto.py`, `investigar.py`,
`direcciones.py`, `sesion.py` y `cerrar.py` no llaman a un modelo: no cuestan
nada.

# Módulo 2. La instantánea de accesibilidad

Cómo ve una página un agente: la instantánea de accesibilidad, el rol y el nombre
accesible, y cuándo hace falta una captura. Todo sobre el portal de práctica.

| Lección | Carpeta | Qué lleva |
|---|---|---|
| Dos maneras de ver una página: instantánea y captura | [`01-dos-formas`](01-dos-formas/) | `dos-formas.ipynb` |
| Leer el árbol de accesibilidad de una instantánea | [`02-arbol`](02-arbol/) | `arbol.sh` |
| Rol y nombre accesible: lo que usa el agente para apuntar | [`03-roles`](03-roles/) | `prueba_roles.py` y `roles.ipynb` |
| Decidir entre instantánea y captura en una página real | [`04-cuando-captura`](04-cuando-captura/) | `cuando-captura.ipynb` |
| Dejar una página legible para un agente | [`05-pagina-legible`](05-pagina-legible/) | `pagina-legible.ipynb` y `prueba_legible.py` |

Antes de ejecutar nada, desde la carpeta del repositorio:

```bash
uv sync
uv run python datos/descargar.py
uv run python datos/portal/servidor.py 8931
npm install -g @playwright/cli@latest
playwright-cli install-browser
```

Las lecciones de este módulo usan Playwright CLI desde la terminal, con una
sesión aislada llamada `alumno`. La explicación de cada paso está en la lección
del curso.

Además de las lecciones, esta carpeta tiene tres extras:

- [`chuleta.md`](chuleta.md): la gramática de la instantánea y las órdenes de
  Playwright CLI, en tabla.
- [`plantillas/auditor_instantanea.py`](plantillas/auditor_instantanea.py): un
  auditor que lee una instantánea y escribe un informe con los controles sin
  nombre, listo para llevar a tu proyecto, con sus pruebas en
  [`pruebas/test_auditor_instantanea.py`](../pruebas/test_auditor_instantanea.py).
- [`practicas/`](practicas/): tres prácticas nuevas, con su solución en
  `practicas/soluciones/`. El detalle está en
  [`practicas/README.md`](practicas/README.md).

Cuánto cuesta ejecutar este módulo: los cuadernos `01`, `04` y `05` llaman a un
modelo y gastan saldo. `03-roles/prueba_roles.py`, `05-pagina-legible/prueba_legible.py`
y `02-arbol/arbol.sh` no llaman a ningún modelo: no cuestan nada.

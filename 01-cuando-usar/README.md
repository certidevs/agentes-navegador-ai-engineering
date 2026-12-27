# Módulo 1. Cuándo usar un agente de navegador

Elegir entre API, script fijo, agente y herramienta de uso del ordenador, con su
coste, su riesgo y su fiabilidad medidos sobre el portal de práctica.

| Lección | Carpeta | Qué lleva |
|---|---|---|
| Cuándo un agente de navegador y cuándo una API | [`01-agente-o-api`](01-agente-o-api/) | `agente-o-api.ipynb` |
| Cuándo un script fijo y cuándo un agente | [`02-script-o-agente`](02-script-o-agente/) | `script-o-agente.ipynb` |
| Coste, riesgo y fiabilidad de cada opción | [`03-coste-riesgo`](03-coste-riesgo/) | `coste-riesgo.ipynb` |
| Elegir la opción para cuatro tareas reales | [`04-elegir-opcion`](04-elegir-opcion/) | `elegir-opcion.ipynb` |

Antes de ejecutar nada, desde la carpeta del repositorio:

```bash
uv sync
uv run python datos/descargar.py
uv run python datos/portal/servidor.py 8931
```

Deja la última orden en otra terminal: el portal tiene que estar abierto mientras
ejecutas los cuadernos. La explicación de cada paso está en la lección del curso.

Además de las lecciones, esta carpeta tiene tres extras:

- [`chuleta.md`](chuleta.md): la sintaxis del módulo, en tabla.
- [`plantillas/cliente_portal.py`](plantillas/cliente_portal.py): un cliente HTTP
  con reintentos, tiempos de espera y registro, listo para llevar a tu proyecto,
  con sus pruebas en [`pruebas/test_cliente_portal.py`](../pruebas/test_cliente_portal.py).
- [`practicas/`](practicas/): tres prácticas nuevas, con su solución en
  `practicas/soluciones/`. El detalle está en
  [`practicas/README.md`](practicas/README.md).

Cuánto cuesta ejecutar este módulo: los cuadernos `01`, `02`, `03` y la última
celda del `04` llaman a un modelo y gastan saldo. Las consultas al portal y los
scripts de Playwright no cuestan nada.
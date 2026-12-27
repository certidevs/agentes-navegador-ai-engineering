# Prácticas del módulo 2

Tres prácticas nuevas, distintas de los ejemplos de la lección y de sus retos.
Ninguna llama a un modelo: no gastan saldo.

| Práctica | Qué resuelve |
|---|---|
| `practica_1.py` | Leer una instantánea a mano: roles, referencias y controles sin nombre |
| `practica_2.py` | Comparar dos instantáneas y ver qué cambió de verdad |
| `practica_3.py` | Un localizador por fila que vale para cualquier envío |

El enunciado está al principio de cada fichero y las comprobaciones, al final.
Rellena las funciones donde pone `raise NotImplementedError` y ejecuta la
práctica desde la carpeta del repositorio:

```bash
uv run python 02-instantanea/practicas/practica_1.py
uv run python 02-instantanea/practicas/practica_2.py
```

La tercera necesita el portal arrancado
(`uv run python datos/portal/servidor.py 8931`). Mientras queden funciones sin
resolver, el script para con un `NotImplementedError`. La solución de cada una
está en `soluciones/`, y también se puede ejecutar:

```bash
uv run python 02-instantanea/practicas/soluciones/practica_1_resuelta.py
```

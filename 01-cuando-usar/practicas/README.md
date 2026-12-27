# Prácticas del módulo 1

Tres prácticas nuevas, distintas de los ejemplos de la lección y de sus retos.
Ninguna llama a un modelo: no gastan saldo.

| Práctica | Qué resuelve |
|---|---|
| `practica_1.py` | Validar lo que el portal guardó y decir por qué falla |
| `practica_2.py` | Leer los estados de los envíos con un script y compararlos |
| `practica_3.py` | El coste del mes a partir de los tokens medidos |

El enunciado está al principio de cada fichero, en forma de comentario, y las
comprobaciones, al final. Rellena las funciones donde pone
`raise NotImplementedError` y ejecuta la práctica desde la carpeta del
repositorio:

```bash
uv run python 01-cuando-usar/practicas/practica_1.py
uv run python 01-cuando-usar/practicas/practica_3.py
```

La segunda necesita el portal arrancado
(`uv run python datos/portal/servidor.py 8931`). Mientras queden funciones sin
resolver, el script para con un `NotImplementedError`. La solución de cada una
está en `soluciones/`, y también se puede ejecutar:

```bash
uv run python 01-cuando-usar/practicas/soluciones/practica_1_resuelta.py
```

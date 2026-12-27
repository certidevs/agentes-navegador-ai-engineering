# Prácticas del módulo 3

Tres prácticas nuevas, distintas de los ejemplos de la lección y de sus retos.
Ninguna llama a un modelo ni abre un navegador: no gastan saldo.

| Práctica | Qué resuelve |
|---|---|
| `practica_1.py` | Elegir qué herramientas del servidor se le pasan al modelo y cuánto pesan |
| `practica_2.py` | Leer el recorrido que dejó el agente y sacar de él lo que hay que comprobar |
| `practica_3.py` | Revisar un fichero de sesión guardado antes de dárselo a un agente |

El enunciado está al principio de cada fichero, en forma de comentario, y las
comprobaciones, al final. Rellena las funciones donde pone
`raise NotImplementedError` y ejecuta la práctica desde la carpeta del
repositorio:

```bash
uv run python 03-playwright-mcp/practicas/practica_1.py
uv run python 03-playwright-mcp/practicas/practica_3.py
```

Mientras queden funciones sin resolver, el script para con un `NotImplementedError`.
La solución de cada una está en `soluciones/`, y también se puede ejecutar:

```bash
uv run python 03-playwright-mcp/practicas/soluciones/practica_2_resuelta.py
```

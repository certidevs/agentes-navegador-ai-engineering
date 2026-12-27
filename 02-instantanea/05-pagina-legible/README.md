# Dejar una página legible para un agente

`pagina-legible.ipynb`: un agente limitado a controles con nombre intenta el alta
en la versión con defectos y en la corregida, con pasos, tokens y coste.
`prueba_legible.py` comprueba los cuatro arreglos por rol y nombre accesible.

Necesita el portal arrancado y Playwright CLI. El cuaderno gasta saldo; la
prueba, no:

```bash
uv run python 02-instantanea/05-pagina-legible/prueba_legible.py \
    "http://127.0.0.1:8931/recogidas/nueva?v=antes"
```

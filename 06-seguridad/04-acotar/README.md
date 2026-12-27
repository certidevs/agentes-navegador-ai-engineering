# Acotar: la política en un fichero

`politica.json` dice a qué direcciones se puede ir, qué acciones están
autorizadas, si se permiten descargas, cuántos pasos y cuántos segundos.
`portal_retos.py` y `fuera.py` arrancan las dos trampas y `acotado.py` las ataca
seis veces con la política aplicada y escribe el parte en `intentos.jsonl`.
`salto.py` enseña el caso que el programa no puede garantizar: un salto que se
cuela. `Dockerfile` y `contenedor.sh` repiten el caso dentro de un contenedor sin
red, para ver que el bloqueo lo pone la red.

Arranca `fuera.py` y `portal_retos.py` antes, cópialos a `datos/portal` y
ejecútalos desde ahí porque importan `servidor`; baja el navegador
(`uv run playwright install chromium`). Ninguno llama a un modelo: no cuestan
nada. El contenedor necesita Docker:

```bash
docker build -t cac-navegador-acotar .
docker run --rm --network none -v "$PWD":/navegador cac-navegador-acotar sh contenedor.sh
```
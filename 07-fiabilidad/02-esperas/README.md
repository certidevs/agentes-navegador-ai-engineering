# Esperas: la pausa contra el estado

`muestras_esperas.py` retarda la llamada a la API del portal uno y cuatro
segundos y mide, en cada caso, cuánto hay que esperar de más leyendo el estado en
vez de dormir un rato fijo.

Arranca el portal antes y baja el navegador (`uv run playwright install
chromium`). No llama a un modelo: no cuesta nada. La explicación está en la
lección del curso.

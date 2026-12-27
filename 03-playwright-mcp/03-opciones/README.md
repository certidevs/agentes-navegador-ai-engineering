# Las opciones del servidor, una a una

`.codex/config.toml` es la configuración de la lección, línea a línea.
`salidas.py` arranca las dos webs de prueba: un enlace corto en el puerto 8932
que redirige a una web de fuera en el 8934. `limites.py` las visita con
`--allowed-origins` para ver qué para la lista, qué se cuela por su lado y qué
abre `browser_run_code_unsafe`. `capacidades.py` lista las herramientas que
aparecen según las `--caps` que pidas.

Arranca antes `salidas.py`, el portal en el 8933 (`uv run python
datos/portal/servidor.py 8933`) y deja instalado el navegador de pruebas.
Ninguno llama a un modelo: no cuesta nada. La explicación está en la lección del
curso.
# Cerrar y volver: el estado entre dos conexiones

`.codex/config.toml` es la configuración de la lección. `sesiones.py` entra en
el portal y vuelve en una segunda conexión, con el perfil en disco y con perfil
aislado, para ver qué se conserva. `guardar.py` guarda la sesión en
`../sesion-portal.json` y `comprobar.py` dice a qué página lleva de verdad cada
fichero de sesión, incluso uno caducado.

Necesitan el portal arrancado en el 8933 (`uv run python datos/portal/servidor.py
8933`) y el navegador de pruebas instalado. Ninguno llama a un modelo: no
cuestan nada. La explicación está en la lección del curso.
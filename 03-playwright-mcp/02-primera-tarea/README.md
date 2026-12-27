# La primera tarea al agente

`.codex/config.toml` declara el servidor en tu proyecto. `recorrido.sh` lee con
`jq` el fichero que la lección guarda con `codex exec --json > recorrido.jsonl`:
qué herramientas usó el agente y con qué campos rellenó el formulario.
`test_recogida.py` deja por escrito lo que tenía que pasar y comprueba después
lo que el portal guardó.

Necesita el portal arrancado en el 8933 (`uv run python datos/portal/servidor.py
8933`) y el navegador de pruebas instalado. `recorrido.sh` lleva además `jq` y el
recorrido generado antes; la prueba, `pytest-playwright` en el entorno
(`uv add pytest-playwright`). Ninguna de las dos llama a un modelo. La
explicación está en la lección del curso.
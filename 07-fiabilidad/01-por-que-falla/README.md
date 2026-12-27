# Por qué falla: el síntoma y la causa

`agente.py` lanza veinte veces la misma tarea y anota cada intento en
`ejecuciones.jsonl`. `muestras_fallos.py` retarda la llamada a la API del portal
para ver de cerca el síntoma de la espera corta y su causa.

Arranca el portal antes, baja el navegador (`uv run playwright install chromium`)
y guarda tu clave en `.env`. `agente.py` **gasta mucho saldo**: veinte tareas de
agente. `muestras_fallos.py` no llama a un modelo. La explicación está en la
lección del curso.

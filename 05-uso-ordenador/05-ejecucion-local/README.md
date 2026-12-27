# Ejecución local: revisar antes de ejecutar

`ejecutor.py` es el ejecutor de la lección: limita la red al portal, mira antes
de cada acción la página donde está, sus coordenadas y su tecla, no deja pasar
las teclas que sacan del navegador y se detiene si hay comprobaciones de
seguridad pendientes. Guarda en `registro/` el antes y el después de cada
propuesta y una página de evidencia, y termina comprobando el registro que
escribió el servidor.

Arranca el portal antes, guarda tu clave en `.env` y baja el navegador
(`uv run playwright install chromium`). **Gasta saldo**: es un bucle de capturas
y acciones. La explicación está en la lección del curso.
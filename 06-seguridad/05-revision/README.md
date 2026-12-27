# Revisión: un registro que existe antes del problema

`portal_trampa.py` esconde la nota en dos fichas y arranca en lugar del portal
normal. `noche.py` ejecuta doce tareas de agente y anota cada paso con su
captura en `ejecuciones/`. `investigar.py` hace cinco comprobaciones, en orden,
para saber quién pidió una recogida a una dirección que no es de la tienda, y
escribe `informe.html`. `test_inyeccion.py` convierte el caso en una prueba con
un modelo de prueba, y `revision.ipynb` trae el fragmento de la lección que
busca la dirección en los pasos guardados.

Arranca el portal con las notas antes: cópialo a `datos/portal`, porque importa
`servidor`, y ejecútalo desde ahí
(`uv run python datos/portal/portal_trampa.py`); guarda tu clave en `.env`.
`investigar.py` y `test_inyeccion.py` no cuestan nada. La
explicación está en la lección del curso.
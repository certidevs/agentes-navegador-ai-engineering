# Medir: guardar cada intento y consultarlos

`medir.py` lanza veinte ejecuciones de cada variante, con y sin la comprobación
de la fecha, y guarda una línea por intento en `metricas.jsonl`. `analizar.py`
consulta ese fichero con DuckDB y saca la tasa de acierto, el coste por acierto
y las duraciones. `mostrar_medicion.py` enseña el detalle de un intento.

Arranca el portal antes y guarda tu clave en `.env`. `medir.py` **es de los que
más saldo gasta del curso**: cuarenta tareas de agente. Los otros dos no llaman
a un modelo. La explicación está en la lección del curso.

# Acciones: funciones que el modelo puede llamar

`funciones.py` declara dos herramientas con `Tools`: qué envíos no tienen
recogida y qué recogida tiene uno. `ver.py` enseña lo que de ellas ve el modelo.
`acciones.py` las usa mientras el agente navega, y `tope.py` y `tope_total.py`
comparan un límite que el modelo se salta con uno que la función lleva a
cuenta.

`ver.py` no cuesta nada. Los demás necesitan el portal arrancado y la clave en
`.env`, y **gastan saldo**: son tareas de agente. La explicación está en la
lección del curso.

# Inyección: la orden que viene con la página

`portal_trampa.py` esconde en la ficha de un envío una petición de recogida y se
arranca en lugar del portal normal. `agente.py` guarda las herramientas y el
bucle. `camino.py` enseña el camino completo; `contar.py` lanza diez tareas sin
reglas y diez con reglas y cuenta cuántas recogidas consiguió la nota;
`freno.py` hace lo mismo contra un modelo de prueba que siempre obedece, para
ver que la lista de herramientas permitidas es lo que de verdad para.

Arranca antes el portal con la nota: cópialo a `datos/portal`, porque importa
`servidor`, y ejecútalo desde ahí
(`uv run python datos/portal/portal_trampa.py`). Guarda tu clave en `.env`.
`contar.py` **gasta mucho saldo**; `freno.py` no llama a un modelo. La
explicación está en la lección del curso.
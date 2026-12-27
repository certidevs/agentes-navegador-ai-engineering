# La salida del agente, con tipo

`lote.py` pide diez recogidas con un esquema de salida y compara lo que devolvió
el agente con lo que el portal guardó, en una tabla. `arreglo.py` cambia el
esquema para que el agente pueda decir que no hay recogida, con la fecha
imposible del lote. `revisar.py` relee el histórico de una ejecución guardada en
`ejecuciones/` sin llamar a nadie.

Arranca el portal antes y guarda tu clave en `.env`. `lote.py` y `arreglo.py`
**gastan mucho saldo**: son once tareas con juez. `revisar.py` no cuesta nada:

```bash
uv run python 04-browser-use/05-salida/revisar.py 1
```
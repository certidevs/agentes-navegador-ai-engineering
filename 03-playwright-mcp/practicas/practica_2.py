"""Práctica 2: leer el recorrido que dejó el agente.

Un agente de código guarda todo lo que hizo en un fichero de líneas JSON. Aquí
se lee un recorrido ya escrito para saber qué herramientas usó, con qué valores
rellenó el formulario y dónde terminó. Sirve para comprobar una tarea sin
volver a ejecutarla.

Rellena las funciones donde pone `raise NotImplementedError` y ejecuta:

    uv run python 03-playwright-mcp/practicas/practica_2.py

La solución está en `soluciones/practica_2_resuelta.py`. No llama a un modelo:
no cuesta nada.
"""

RECORRIDO = """
{"type":"thread.started","thread_id":"a1b2c3"}
{"type":"item.completed","item":{"id":"i1","type":"mcp_tool_call","tool":"browser_navigate","arguments":{"url":"http://127.0.0.1:8931/entrar"},"result":{"content":[{"type":"text","text":"- Page Title: Transportes Cumbre"}]}}}
{"type":"item.completed","item":{"id":"i2","type":"mcp_tool_call","tool":"browser_click","arguments":{"target":"text=Aceptar cookies"},"result":{"content":[{"type":"text","text":"- Page URL: http://127.0.0.1:8931/entrar"}]}}}
{"type":"item.completed","item":{"id":"i3","type":"mcp_tool_call","tool":"browser_fill_form","arguments":{"fields":[{"target":"#usuario","name":"Usuario","type":"textbox","value":"brujula"},{"target":"#clave","name":"Clave","type":"textbox","value":"prueba-brujula"}]},"result":{"content":[{"type":"text","text":"ok"}]}}}
{"type":"item.completed","item":{"id":"i4","type":"mcp_tool_call","tool":"browser_fill_form","arguments":{"fields":[{"target":"#fecha","name":"Fecha","type":"textbox","value":"05/01/2026"},{"target":"#bultos","name":"Bultos","type":"spinbutton","value":"2"},{"target":"#direccion","name":"Dirección","type":"textbox","value":"Camino del Refugio 17, Jaca"}]},"result":{"content":[{"type":"text","text":"ok"}]}}}
{"type":"item.completed","item":{"id":"i5","type":"mcp_tool_call","tool":"browser_click","arguments":{"target":"form[action='/recogidas'] button"},"result":{"content":[{"type":"text","text":"- Page URL: http://127.0.0.1:8931/recogidas"}]}}}
{"type":"item.completed","item":{"id":"i6","type":"agent_message","phase":"final_answer","text":"Recogida pedida para el 05/01/2026."}}
"""


def eventos(texto: str) -> list[dict]:
    """Los objetos JSON del recorrido, uno por línea que sea JSON."""
    raise NotImplementedError


def herramientas(texto: str) -> list[str]:
    """Las herramientas del navegador que llamó el agente, en orden."""
    raise NotImplementedError


def campos_rellenados(texto: str) -> list[tuple[str, str]]:
    """Cada par nombre y valor de las llamadas a `browser_fill_form`."""
    raise NotImplementedError


def respuesta(texto: str) -> str:
    """Lo que el agente escribió al terminar, o cadena vacía."""
    raise NotImplementedError


def ultima_pagina(texto: str) -> str:
    """La última dirección que un resultado marcó con `- Page URL:`, o cadena vacía."""
    raise NotImplementedError


def informe(texto: str) -> str:
    """Una línea para quien revisa la tarea.

    Con este recorrido sale `"5 llamadas al navegador, 5 campos rellenados,
    terminó en http://127.0.0.1:8931/recogidas"`.
    """
    raise NotImplementedError


if __name__ == "__main__":
    assert eventos("") == []
    assert eventos("esto no es un evento") == []
    assert len(eventos(RECORRIDO)) == 7

    assert herramientas(RECORRIDO) == [
        "browser_navigate", "browser_click", "browser_fill_form",
        "browser_fill_form", "browser_click",
    ]
    assert herramientas("") == []

    assert campos_rellenados(RECORRIDO) == [
        ("Usuario", "brujula"), ("Clave", "prueba-brujula"),
        ("Fecha", "05/01/2026"), ("Bultos", "2"),
        ("Dirección", "Camino del Refugio 17, Jaca"),
    ]

    assert respuesta(RECORRIDO) == "Recogida pedida para el 05/01/2026."
    assert respuesta("") == ""

    assert ultima_pagina(RECORRIDO) == "http://127.0.0.1:8931/recogidas"
    assert ultima_pagina("") == ""

    assert informe(RECORRIDO) == (
        "5 llamadas al navegador, 5 campos rellenados, "
        "terminó en http://127.0.0.1:8931/recogidas"
    )

    print("Práctica superada:", informe(RECORRIDO))

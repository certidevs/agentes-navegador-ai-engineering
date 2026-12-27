"""Solución de la práctica 2: leer el recorrido del agente.

    uv run python 03-playwright-mcp/practicas/soluciones/practica_2_resuelta.py
"""

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from practica_2 import (  # noqa: E402
    RECORRIDO,
    campos_rellenados,
    eventos,
    informe,
    herramientas,
    respuesta,
    ultima_pagina,
)

RECORRIDO = """
{"type":"thread.started","thread_id":"a1b2c3"}
{"type":"item.completed","item":{"id":"i1","type":"mcp_tool_call","tool":"browser_navigate","arguments":{"url":"http://127.0.0.1:8931/entrar"},"result":{"content":[{"type":"text","text":"- Page Title: Transportes Cumbre"}]}}}
{"type":"item.completed","item":{"id":"i2","type":"mcp_tool_call","tool":"browser_click","arguments":{"target":"text=Aceptar cookies"},"result":{"content":[{"type":"text","text":"- Page URL: http://127.0.0.1:8931/entrar"}]}}}
{"type":"item.completed","item":{"id":"i3","type":"mcp_tool_call","tool":"browser_fill_form","arguments":{"fields":[{"target":"#usuario","name":"Usuario","type":"textbox","value":"brujula"},{"target":"#clave","name":"Clave","type":"textbox","value":"prueba-brujula"}]},"result":{"content":[{"type":"text","text":"ok"}]}}}
{"type":"item.completed","item":{"id":"i4","type":"mcp_tool_call","tool":"browser_fill_form","arguments":{"fields":[{"target":"#fecha","name":"Fecha","type":"textbox","value":"05/01/2026"},{"target":"#bultos","name":"Bultos","type":"spinbutton","value":"2"},{"target":"#direccion","name":"Dirección","type":"textbox","value":"Camino del Refugio 17, Jaca"}]},"result":{"content":[{"type":"text","text":"ok"}]}}}
{"type":"item.completed","item":{"id":"i5","type":"mcp_tool_call","tool":"browser_click","arguments":{"target":"form[action='/recogidas'] button"},"result":{"content":[{"type":"text","text":"- Page URL: http://127.0.0.1:8931/recogidas"}]}}}
{"type":"item.completed","item":{"id":"i6","type":"agent_message","phase":"final_answer","text":"Recogida pedida para el 05/01/2026."}}
"""



def _llamadas(texto):
    """Los elementos del recorrido que son una llamada al navegador."""
    for evento in eventos(texto):
        elemento = evento.get("item", {})
        if elemento.get("type") == "mcp_tool_call":
            yield elemento


def eventos(texto):
    return [json.loads(linea) for linea in texto.splitlines()
            if linea.strip().startswith("{")]


def herramientas(texto):
    return [llamada["tool"] for llamada in _llamadas(texto)]


def campos_rellenados(texto):
    return [
        (campo["name"], campo["value"])
        for llamada in _llamadas(texto)
        if llamada["tool"] == "browser_fill_form"
        for campo in llamada["arguments"]["fields"]
    ]


def respuesta(texto):
    for evento in eventos(texto):
        if evento.get("item", {}).get("phase") == "final_answer":
            return evento["item"].get("text", "")
    return ""


def ultima_pagina(texto):
    direcciones = []
    for llamada in _llamadas(texto):
        for trozo in llamada.get("result", {}).get("content", []):
            for linea in trozo.get("text", "").splitlines():
                if linea.startswith("- Page URL:"):
                    direcciones.append(linea.removeprefix("- Page URL:").strip())
    return direcciones[-1] if direcciones else ""


def informe(texto):
    return (
        f"{len(herramientas(texto))} llamadas al navegador, "
        f"{len(campos_rellenados(texto))} campos rellenados, "
        f"terminó en {ultima_pagina(texto)}"
    )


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

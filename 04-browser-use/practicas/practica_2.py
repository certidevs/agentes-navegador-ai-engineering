"""Práctica 2: buscar la contraseña en lo que_viaja y taparla.

La lección pasa la contraseña por su nombre para que no viaje escrita. Aquí se
comprueba lo contrario: se revisa lo que el agente dejó escrito, en sus
mensajes, en el código que ejecutó y en las direcciones que visitó, y se escribe
una versión tapada para guardarla.

Rellena las funciones donde pone `raise NotImplementedError` y ejecuta:

    uv run python 04-browser-use/practicas/practica_2.py

La solución está en `soluciones/practica_2_resuelta.py`. No llama a un modelo:
no cuesta nada.
"""

CLAVE = "prueba-brujula"

# Lo que quedó escrito durante una ejecución. Cada parte sabe dónde se guardó.
MENSAJES = [
    {"parte": "mensaje", "texto": "Voy a entrar con brujula y prueba-brujula"},
    {"parte": "codigo", "texto": "await page.fill('#clave', 'prueba-brujula')"},
    {"parte": "direccion", "texto": "http://127.0.0.1:8931/entrar?clave=prueba-brujula"},
    {"parte": "mensaje", "texto": "He entrado en el panel"},
]


def fugan(mensajes: list[dict]) -> list[str]:
    """Dónde aparece la contraseña escrita, en el orden del histórico.

    Sin repeticiones: si dos partes la llevan, cada una cuenta una vez.
    """
    raise NotImplementedError


def tapar(texto: str) -> str:
    """El mismo texto con la contraseña cambiada por `[oculto]`."""
    raise NotImplementedError


def sin_fuga(mensajes: list[dict]) -> list[str]:
    """Cada texto tapado, para poder guardar el histórico."""
    raise NotImplementedError


def informe(mensajes: list[dict]) -> str:
    """Una línea para el que revisa la ejecución.

    Con estos datos sale `"fuga en: mensaje, codigo, direccion"`. Si no hay
    ninguna, sale `"sin fuga"`.
    """
    raise NotImplementedError


if __name__ == "__main__":
    assert fugan(MENSAJES) == ["mensaje", "codigo", "direccion"]
    assert fugan([MENSAJES[3]]) == []
    assert fugan([MENSAJES[0], MENSAJES[1]]) == ["mensaje", "codigo"]

    assert tapar(MENSAJES[1]["texto"]) == "await page.fill('#clave', '[oculto]')"
    assert tapar("nada que ocultar") == "nada que ocultar"

    assert sin_fuga(MENSAJES) == [
        "Voy a entrar con brujula y [oculto]",
        "await page.fill('#clave', '[oculto]')",
        "http://127.0.0.1:8931/entrar?clave=[oculto]",
        "He entrado en el panel",
    ]
    assert CLAVE not in "".join(sin_fuga(MENSAJES))

    assert informe(MENSAJES) == "fuga en: mensaje, codigo, direccion"
    assert informe([MENSAJES[3]]) == "sin fuga"

    print("Práctica superada:", informe(MENSAJES))

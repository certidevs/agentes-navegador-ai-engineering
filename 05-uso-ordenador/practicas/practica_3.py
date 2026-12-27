"""Práctica 3: la evidencia de lo que ejecutó el agente.

La lección guarda un par de capturas por acción y una página con las dos al
lado. Aquí se escribe esa página a partir de los datos ya recogidos, con el
texto escapado para que un título inventado no rompa el HTML.

Rellena las funciones donde pone `raise NotImplementedError` y ejecuta:

    uv run python 05-uso-ordenador/practicas/practica_3.py

La solución está en `soluciones/practica_3_resuelta.py`. No llama a un modelo ni
abre un navegador: no cuesta nada.
"""

from html import escape

ACCIONES = [
    {"numero": 1, "titulo": "Clic fuera de la ventana",
     "resultado": "RECHAZADA: clic fuera de la ventana",
     "antes": "accion-01-antes.png", "despues": "accion-01-despues.png"},
    {"numero": 2, "titulo": "Dirección <script>alert(1)</script>",
     "resultado": "ACEPTADA: clic",
     "antes": "accion-02-antes.png", "despues": "accion-02-despues.png"},
]


def escapa(texto: str) -> str:
    """El texto sin sus signos de HTML, para poder escribirlo dentro de la página."""
    raise NotImplementedError


def par(datos: dict) -> str:
    """Las dos figuras de una acción: el antes y el después.

    Debe llevar un `figcaption` con `Antes` y `Despues`, la imagen con su
    `src` y un `alt` que explique qué se ve.
    """
    raise NotImplementedError


def pagina(acciones: list[dict]) -> str:
    """La página entera, en español, con un título y una sección por acción.

    Empieza por `<html lang="es">` y lleva un `title` con el número de acciones.
    """
    raise NotImplementedError


def registradas(acciones: list[dict]) -> list[str]:
    """Una línea por acción: `"3 ACEPTADA"` o `"1 RECHAZADA: ..."`, con su número."""
    raise NotImplementedError


def informe(acciones: list[dict]) -> str:
    """Una línea para el que revisa.

    Con estos datos sale `"2 acciones registradas: 1 aceptada, 1 rechazada"`.
    """
    raise NotImplementedError


if __name__ == "__main__":
    assert escapa("Av. Monte 12") == "Av. Monte 12"
    assert escapa('<b>"x"</b>') == "&lt;b&gt;&quot;x&quot;&lt;/b&gt;"
    assert "<" not in escapa("<script>")

    par_uno = par(ACCIONES[0])
    assert "Antes" in par_uno and "Despues" in par_uno
    assert 'src="accion-01-antes.png"' in par_uno
    assert par_uno.count("<figure") == 2
    par_dos = par(ACCIONES[1])
    assert par_dos.count("<figure") == 2

    texto = pagina(ACCIONES)
    assert "<script>" not in texto
    assert "&lt;script&gt;" in texto
    assert texto.startswith("<!doctype html>")
    assert '<html lang="es">' in texto
    assert "2 acciones" in texto
    assert texto.count("<figure") == 4

    assert registradas(ACCIONES) == [
        "1 RECHAZADA: clic fuera de la ventana", "2 ACEPTADA: clic",
    ]

    assert informe(ACCIONES) == "2 acciones registradas: 1 aceptada, 1 rechazada"

    print("Práctica superada:", informe(ACCIONES))

"""Práctica 2: qué localizador sigue apuntando al botón de verdad.

La lección cambia el botón de sitio y ve cuál prueba se cae. Aquí se elige el
localizador antes de escribir la prueba: cuál encuentra un solo elemento en la
instantánea y cuál depende de la posición, que es lo que se rompe.

Rellena las funciones donde pone `raise NotImplementedError` y ejecuta:

    uv run python 07-fiabilidad/practicas/practica_2.py

La solución está en `soluciones/practica_2_resuelta.py`. No llama a un modelo ni
abre un navegador: no cuesta nada.
"""

# La instantánea de accesibilidad del formulario de recogidas.
INSTANTANEA = """- banner:
  - link "Portal de clientes"
- main:
  - heading "Nueva recogida" [level=1]
  - textbox "Fecha de recogida (dd/mm/aaaa)"
  - spinbutton "Bultos"
  - textbox "Dirección de recogida"
  - button "Solicitar recogida"
  - button "Pedir recogida"
  - button ""
"""
# Tres maneras de apuntar al botón, y el texto que buscan.
LOCALIZADORES = [
    ("get_by_role('button', name='Solicitar recogida')", "Solicitar recogida"),
    ("get_by_role('button', name='Pedir recogida')", "Pedir recogida"),
    ("locator('main > form > button:nth-child(4)')", ""),
]
# Lo que delata un localizador que depende de la posición.
OBSOLETO = ("nth-child", "nth(", ">>", "[0]", ".first")


def lineas(instantanea: str) -> list[str]:
    """Las líneas con contenido, sin su sangría ni las de antes ni las de después."""
    raise NotImplementedError


def encuentran(instantanea: str, nombre: str) -> int:
    """Cuántos botones de esa instantánea llevan ese nombre exacto.

    Con un nombre vacío no cuenta nada: hay que devolver 0.
    """
    raise NotImplementedError


def estable(localizador: str) -> bool:
    """Si ese localizador no depende de la posición en la página."""
    raise NotImplementedError


def elegibles(instantanea: str, localizadores: list[tuple[str, str]]) -> list[str]:
    """Los localizadores que encuentran un solo botón y no dependen de la posición."""
    raise NotImplementedError


def informe(instantanea: str, localizadores: list[tuple[str, str]]) -> str:
    """Una línea para quien escribe la prueba.

    Con estos datos sale `"2 de 3 sirven: "` seguido de los dos localizadores
    buenos, separados por coma. Si ninguno sirve, solo la primera parte.
    """
    raise NotImplementedError


if __name__ == "__main__":
    assert lineas(INSTANTANEA) == [
        "- banner:",
        '- link "Portal de clientes"',
        "- main:",
        '- heading "Nueva recogida" [level=1]',
        '- textbox "Fecha de recogida (dd/mm/aaaa)"',
        '- spinbutton "Bultos"',
        '- textbox "Dirección de recogida"',
        '- button "Solicitar recogida"',
        '- button "Pedir recogida"',
        '- button ""',
    ]
    assert lineas("") == []

    assert encuentran(INSTANTANEA, "Solicitar recogida") == 1
    assert encuentran(INSTANTANEA, "Pedir recogida") == 1
    assert encuentran(INSTANTANEA, "Nueva recogida") == 0
    assert encuentran(INSTANTANEA, "") == 0

    assert estable("get_by_role('button', name='Entrar')") is True
    assert estable("locator('main > form > button:nth-child(4)')") is False
    assert estable("page.locator('#boton').first") is False
    assert estable("page.get_by_label('Bultos')") is True

    assert elegibles(INSTANTANEA, LOCALIZADORES) == [
        "get_by_role('button', name='Solicitar recogida')",
        "get_by_role('button', name='Pedir recogida')",
    ]
    assert elegibles(INSTANTANEA, LOCALIZADORES[:1]) == [
        "get_by_role('button', name='Solicitar recogida')",
    ]
    assert elegibles(INSTANTANEA, LOCALIZADORES[2:]) == []

    assert informe(INSTANTANEA, LOCALIZADORES) == (
        "2 de 3 sirven: get_by_role('button', name='Solicitar recogida'), "
        "get_by_role('button', name='Pedir recogida')"
    )
    assert informe(INSTANTANEA, LOCALIZADORES[2:]) == "0 de 1 sirven"

    print("Práctica superada:", informe(INSTANTANEA, LOCALIZADORES))

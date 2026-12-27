"""Práctica 1: leer la instantánea a mano.

La lección lee una instantánea línea a línea. Aquí escribes las funciones que
hacen esa lectura por ti, sobre la instantánea de una tabla de envíos que está
al principio del fichero.

Rellena las funciones donde pone `raise NotImplementedError` y ejecuta:

    uv run python 02-instantanea/practicas/practica_1.py

La solución está en `soluciones/practica_1_resuelta.py`.
"""

INSTANTANEA = """
- table "Envíos de la tienda":
  - rowgroup:
    - row "BR-24011 Entregado Ver detalle Seguir BR-24011":
      - cell "BR-24011"
      - cell "Ver detalle":
        - button "Ver detalle"
      - cell "Seguir BR-24011":
        - checkbox "Seguir BR-24011" [ref=e33]
    - row "BR-24077 En reparto Ver detalle Seguir BR-24077":
      - cell "BR-24077"
      - cell "Seguir BR-24077":
        - checkbox "Seguir BR-24077"
  - textbox
  - button "Entrar" [ref=e11]
"""


def lineas(texto: str) -> list[str]:
    """Las líneas con su sangría y sin las vacías. Este paso ya está hecho."""
    return [linea for linea in texto.splitlines() if linea.strip()]


def sangria(linea: str) -> int:
    """Cuántos espacios tiene la línea antes del guion."""
    raise NotImplementedError


def roles(texto: str) -> dict:
    """Cuántas veces aparece cada rol. Las claves son los roles, sin comillas."""
    raise NotImplementedError


def referencia(linea: str):
    """La referencia entre corchetes (`e33`), o `None` si la línea no trae ninguna."""
    raise NotImplementedError


def sin_nombre(texto: str) -> list[str]:
    """Las líneas de controles interactivos que no traen nombre entre comillas.

    Devuelve el texto de la línea sin sangría, como `"textbox"` o `"button"`.
    Los roles que cuentan como control son: button, checkbox, combobox, link,
    radio, searchbox, spinbutton y textbox.
    """
    raise NotImplementedError


def localizador(rol: str, nombre: str) -> str:
    """El localizador de Playwright que apunta a ese elemento.

    Para `checkbox` y `Seguir BR-24077` devuelve la cadena:
    `page.get_by_role("checkbox", name="Seguir BR-24077")`.
    """
    raise NotImplementedError


if __name__ == "__main__":
    assert sangria("    - cell \"BR-24011\"") == 4
    assert sangria("- main:") == 0

    cuentas = roles(INSTANTANEA)
    assert cuentas == {"table": 1, "rowgroup": 1, "row": 2, "cell": 5,
                       "button": 2, "checkbox": 2, "textbox": 1}, cuentas

    assert referencia('- checkbox "Seguir BR-24077" [ref=e33]') == "e33"
    assert referencia('- checkbox "Seguir BR-24077"') is None

    assert sin_nombre(INSTANTANEA) == ["textbox"], sin_nombre(INSTANTANEA)

    assert localizador("checkbox", "Seguir BR-24077") == (
        'page.get_by_role("checkbox", name="Seguir BR-24077")'
    )

    print("Práctica superada:", len(cuentas), "roles distintos en la instantánea")
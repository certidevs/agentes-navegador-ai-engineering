"""Práctica 2: comparar dos instantáneas y ver qué cambió de verdad.

La lección marca una casilla y comprueba que solo cambia su línea. Esto se
escribe como un programa: comparas la instantánea de antes y la de después y
dices qué se añadió, qué se quitó y qué líneas cambiaron.

Rellena las funciones donde pone `raise NotImplementedError` y ejecuta:

    uv run python 02-instantanea/practicas/practica_2.py

La solución está en `soluciones/practica_2_resuelta.py`.
"""

ANTES = """
- table "Envíos":
  - row "BR-24011 Entregado":
    - checkbox "Seguir BR-24011"
    - button "Ver detalle"
- button "Entrar" [ref=e11]
"""

DESPUES = """
- table "Envíos":
  - row "BR-24011 Entregado":
    - checkbox "Seguir BR-24011" [checked]
    - button "Ver detalle"
- button "Entrar" [ref=e11]
"""

OTRA_PAGINA = """
- main:
  - heading "Envíos de la tienda" [level=1]
  - table "Envíos":
    - row "BR-24011 Entregado":
      - checkbox "Seguir BR-24011" [checked]
"""


def lineas(texto: str) -> list[str]:
    """Las líneas sin sangría ni vacías, en orden. Este paso ya está hecho."""
    return [linea.strip() for linea in texto.splitlines() if linea.strip()]


def cambiadas(antes: str, despues: str) -> list:
    """Las posiciones donde la línea existe en las dos pero es distinta.

    Devuelve una lista de tuplas `(posicion, linea_antes, linea_despues)`.
    """
    raise NotImplementedError


def diferencia(antes: str, despues: str) -> dict:
    """Un dict con tres listas: `añadidas`, `quitadas` y `cambiadas`.

    Las líneas se comparan por su posición. `cambiadas` son las posiciones donde
    las dos existen pero no son iguales, cada una como tupla
    `(posicion, linea_antes, linea_despues)`. `añadidas` y `quitadas` son las
    líneas que sobran al final cuando las dos listas no tienen el mismo largo.
    """
    raise NotImplementedError


def solo_una_cosa(antes: str, despues: str) -> bool:
    """Si el cambio es una sola línea, y ninguna fila se añade ni se quita."""
    raise NotImplementedError


def informe(antes: str, despues: str) -> str:
    """Una línea que resume el cambio.

    Con una sola línea cambiada: `"cambia 1 línea: checkbox"`.
    Con más cosas: `"cambian N cosas en M líneas"`, con N el total de las tres
    listas y M el número de líneas distintas.
    """
    raise NotImplementedError


if __name__ == "__main__":
    assert lineas(ANTES)[0] == '- table "Envíos":'
    assert len(lineas(ANTES)) == 5

    assert cambiadas(ANTES, DESPUES) == [
        (2, '- checkbox "Seguir BR-24011"', '- checkbox "Seguir BR-24011" [checked]')
    ], cambiadas(ANTES, DESPUES)

    assert diferencia(ANTES, DESPUES) == {
        "añadidas": [], "quitadas": [],
        "cambiadas": [(2, '- checkbox "Seguir BR-24011"',
                       '- checkbox "Seguir BR-24011" [checked]')],
    }

    assert solo_una_cosa(ANTES, DESPUES) is True
    assert solo_una_cosa(ANTES, OTRA_PAGINA) is False

    assert informe(ANTES, DESPUES) == "cambia 1 línea: checkbox"
    assert informe(ANTES, OTRA_PAGINA).startswith("cambian")

    print("Práctica superada:", informe(ANTES, DESPUES))
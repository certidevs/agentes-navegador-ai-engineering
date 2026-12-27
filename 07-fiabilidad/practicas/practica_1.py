"""Práctica 1: cuánto hay que esperar, sacado de las muestras medidas.

La lección compara una pausa fija con esperar el estado de la página. Aquí se
trabajan sobre las muestras ya medidas: saber si la página respondió en las dos
primeras pruebas, la mediana de cada demora y el tiempo de espera que hay que
poner para que no falle nunca.

Rellena las funciones donde pone `raise NotImplementedError` y ejecuta:

    uv run python 07-fiabilidad/practicas/practica_1.py

La solución está en `soluciones/practica_1_resuelta.py`. No llama a un modelo ni
abre un navegador: no cuesta nada.
"""

# Cuatro consultas al portal, con la API retardada uno y cuatro segundos.
MUESTRAS = [
    {"demora": 1, "tras_2s": "vacío", "espera_adicional": 0.0},
    {"demora": 4, "tras_2s": "vacío", "espera_adicional": 2.1},
    {"demora": 4, "tras_2s": "vacío", "espera_adicional": 1.9},
    {"demora": 1, "tras_2s": "BR-24077: En reparto", "espera_adicional": 0.0},
]
MARGEN = 1.0


def leyo_antes(muestra: dict) -> bool:
    """Si la página ya tenía el estado cuando se miró a los dos segundos."""
    raise NotImplementedError


def medianas(muestras: list[dict]) -> dict[int, float]:
    """La espera adicional mediana de cada demora, con una clave por demora."""
    raise NotImplementedError


def tiempo_seguro(muestras: list[dict]) -> float:
    """El tiempo de espera que hay que poner, con el margen sumado."""
    raise NotImplementedError


def informe(muestras: list[dict]) -> str:
    """Una línea para quien escribe la prueba.

    Con estas muestras sale `"4 muestras, 1 leídas antes de esperar, espera segura 3.1 s"`.
    """
    raise NotImplementedError


if __name__ == "__main__":
    assert leyo_antes(MUESTRAS[3]) is True
    assert leyo_antes(MUESTRAS[0]) is False
    assert sum(leyo_antes(m) for m in MUESTRAS) == 1

    assert medianas(MUESTRAS) == {1: 0.0, 4: 2.0}
    assert medianas([]) == {}

    assert tiempo_seguro(MUESTRAS) == 3.1
    assert tiempo_seguro([]) == MARGEN
    assert tiempo_seguro([MUESTRAS[1]]) == 3.1

    assert informe(MUESTRAS) == (
        "4 muestras, 1 leídas antes de esperar, espera segura 3.1 s"
    )
    assert informe([]) == "0 muestras, 0 leídas antes de esperar, espera segura 1.0 s"

    print("Práctica superada:", informe(MUESTRAS))

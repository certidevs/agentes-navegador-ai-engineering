"""Práctica 2: cuánto pesa cada vuelta del bucle y cuánto cuesta el recorrido.

Cada vuelta del bucle de uso del ordenador manda una captura, y la captura pesa
tokens. Aquí se suma el uso de las vueltas medidas, se separa la parte de la
imagen y se calcula el coste de un recorrido entero.

Rellena las funciones donde pone `raise NotImplementedError` y ejecuta:

    uv run python 05-uso-ordenador/practicas/practica_2.py

La solución está en `soluciones/practica_2_resuelta.py`. No llama a un modelo:
no cuesta nada.
"""

# Dólares por millón de tokens: entrada, lectura de caché, escritura de caché y salida.
TARIFA = (0.10, 0.01, 0.125, 0.50)
# Las vueltas de un recorrido de tres pasos, ya medidas.
VUELTAS = [
    {"entrada": 1300, "imagen": 1000, "salida": 40},
    {"entrada": 2400, "imagen": 1000, "salida": 60},
    {"entrada": 2500, "imagen": 1000, "salida": 80},
]


def texto(uso: dict) -> int:
    """Los tokens de entrada que no son la imagen."""
    raise NotImplementedError


def dolares(uso: dict) -> float:
    """Lo que costó esa vuelta, en dólares.

    La entrada se paga a precio de entrada; la salida, a precio de salida. Aquí
    no hay caché, así que la parte de lectura y escritura vale cero.
    """
    raise NotImplementedError


def por_recorrido(vueltas: list[dict]) -> float:
    """El coste de todo el recorrido, en dólares."""
    raise NotImplementedError


def parte_imagen(vueltas: list[dict]) -> float:
    """La proporción de los tokens de entrada que son imagen, entre 0 y 1."""
    raise NotImplementedError


def por_dia(vueltas: list[dict], recorridos: int) -> float:
    """Lo que cuestan `recorridos` recorridos, redondeado a seis decimales."""
    raise NotImplementedError


def informe(vueltas: list[dict], recorridos: int) -> str:
    """Una línea para el que aprueba el gasto.

    Con estos datos sale `"3 vueltas, 48% de imagen, 0.000410 USD, 0.082000 USD al día"`
    con doscientos recorridos al día.
    """
    raise NotImplementedError


if __name__ == "__main__":
    assert texto(VUELTAS[0]) == 300
    assert texto({"entrada": 1000, "imagen": 1000, "salida": 0}) == 0

    assert dolares(VUELTAS[0]) == 0.00005, dolares(VUELTAS[0])
    assert dolares({"entrada": 1_000_000, "imagen": 0, "salida": 0}) == 0.10
    assert round(dolares({"entrada": 0, "imagen": 0, "salida": 1_000_000}), 6) == 0.50

    assert round(por_recorrido(VUELTAS), 6) == 0.00041, por_recorrido(VUELTAS)
    assert por_recorrido([]) == 0.0

    assert round(parte_imagen(VUELTAS), 2) == 0.48
    assert parte_imagen([{"entrada": 10, "imagen": 0, "salida": 0}]) == 0.0

    assert por_dia(VUELTAS, 200) == 0.082, por_dia(VUELTAS, 200)

    assert informe(VUELTAS, 200) == (
        "3 vueltas, 48% de imagen, 0.000410 USD, 0.082000 USD al día"
    )

    print("Práctica superada:", informe(VUELTAS, 200))

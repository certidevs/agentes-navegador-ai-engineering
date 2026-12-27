"""Práctica 3: el presupuesto del mes.

La lección calcula cuántos dólares gasta una ejecución. Aquí se da un paso
más: con lo que cuesta cada ejecución, decidir si el mes cabe en el presupuesto
del equipo y escribir el aviso que se entrega al que paga.

Rellena las funciones donde pone `raise NotImplementedError` y ejecuta:

    uv run python 01-cuando-usar/practicas/practica_3.py

La solución está en `soluciones/practica_3_resuelta.py`.
"""

# USD por millón de tokens: entrada, lectura de caché, escritura de caché y salida.
TARIFA = (0.10, 0.01, 0.125, 0.50)


def dolares(uso: dict) -> float:
    """Lo que ha costado una ejecución, en dólares.

    `uso` trae `entrada`, `lectura`, `escritura` y `salida`, con sus tokens. La
    entrada total ya incluye la parte leída y la escrita de la caché: hay que
    restarlas y pagar cada trozo a su precio.
    """
    raise NotImplementedError


def por_ejecucion(usos: list[dict]) -> float:
    """La media de lo que han costado las ejecuciones medidas."""
    raise NotImplementedError


def cabe(presupuesto: float, coste: float, ejecuciones: int) -> bool:
    """Si `ejecuciones` ejecuciones caben en `presupuesto` con ese coste."""
    raise NotImplementedError


def aviso(coste: float, presupuesto: float, ejecuciones: int) -> str:
    """Una línea para el que paga.

    Si caben: `"N ejecuciones: X.XX USD, caben en Y USD"`, con dos decimales.
    Si no caben: `"N ejecuciones: X.XX USD, faltan Z USD"`, con Z positivo.
    """
    raise NotImplementedError


if __name__ == "__main__":
    una = {"entrada": 10_000, "lectura": 8_000, "escritura": 500, "salida": 300}
    # 1500 de entrada normal, 8000 de lectura, 500 de escritura y 300 de salida.
    assert round(dolares(una), 6) == 0.000443, dolares(una)
    assert dolares({"entrada": 1_000_000, "lectura": 0, "escritura": 0, "salida": 0}) == 0.10

    usos = [una, {"entrada": 20_000, "lectura": 0, "escritura": 0, "salida": 0}]
    assert round(por_ejecucion(usos), 6) == 0.001221, por_ejecucion(usos)
    assert por_ejecucion([]) == 0.0

    coste = por_ejecucion([una] * 10)
    assert cabe(0.10, coste, 200) is True
    assert cabe(0.001, coste, 200) is False
    assert cabe(0.0, 0.0, 0) is True

    assert aviso(coste, 0.10, 200) == "200 ejecuciones: 0.09 USD, caben en 0.10 USD"
    assert aviso(coste, 0.01, 200) == "200 ejecuciones: 0.09 USD, faltan 0.08 USD"

    print("Práctica superada:", aviso(coste, 0.10, 200))
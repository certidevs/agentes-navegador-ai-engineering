"""Solución de la práctica 3: el presupuesto del mes.

    uv run python 01-cuando-usar/practicas/soluciones/practica_3_resuelta.py
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from practica_3 import TARIFA, aviso, cabe, dolares, por_ejecucion  # noqa: E402


def dolares(uso):
    entrada, lectura, escritura, salida = TARIFA
    normal = uso["entrada"] - uso["lectura"] - uso["escritura"]
    pagado = normal * entrada + uso["lectura"] * lectura + uso["escritura"] * escritura
    return (pagado + uso["salida"] * salida) / 1_000_000


def por_ejecucion(usos):
    if not usos:
        return 0.0
    return sum(dolares(uso) for uso in usos) / len(usos)


def cabe(presupuesto, coste, ejecuciones):
    return ejecuciones * coste <= presupuesto


def aviso(coste, presupuesto, ejecuciones):
    total = ejecuciones * coste
    if cabe(presupuesto, coste, ejecuciones):
        return f"{ejecuciones} ejecuciones: {total:.2f} USD, caben en {presupuesto:.2f} USD"
    return f"{ejecuciones} ejecuciones: {total:.2f} USD, faltan {total - presupuesto:.2f} USD"


if __name__ == "__main__":
    una = {"entrada": 10_000, "lectura": 8_000, "escritura": 500, "salida": 300}
    assert round(dolares(una), 6) == 0.000443
    assert dolares({"entrada": 1_000_000, "lectura": 0, "escritura": 0, "salida": 0}) == 0.10

    usos = [una, {"entrada": 20_000, "lectura": 0, "escritura": 0, "salida": 0}]
    assert round(por_ejecucion(usos), 6) == 0.001221
    assert por_ejecucion([]) == 0.0

    coste = por_ejecucion([una] * 10)
    assert cabe(0.10, coste, 200) is True
    assert cabe(0.001, coste, 200) is False
    assert cabe(0.0, 0.0, 0) is True

    assert aviso(coste, 0.10, 200) == "200 ejecuciones: 0.09 USD, caben en 0.10 USD"
    assert aviso(coste, 0.01, 200) == "200 ejecuciones: 0.09 USD, faltan 0.08 USD"

    print("Práctica superada:", aviso(coste, 0.10, 200))

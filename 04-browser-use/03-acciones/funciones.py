import csv
import json
from pathlib import Path

from browser_use import Tools

REGISTRO = Path("recogidas.jsonl")
tools = Tools()


def recogidas_de(pedido_id):
    lineas = REGISTRO.read_text().splitlines() if REGISTRO.exists() else []
    filas = map(json.loads, lineas)
    return [fila for fila in filas if f"pedido {pedido_id}" in fila["direccion"]]


def pendientes(cuantos):
    with open("datos/pedidos.csv", encoding="utf-8") as fichero:
        preparando = [p["pedido_id"] for p in csv.DictReader(fichero)
                      if p["estado"] == "Preparando"]
    return [p for p in preparando if not recogidas_de(p)][:cuantos]


@tools.action("Pedidos en preparación sin recogida, del más antiguo al más nuevo.")
def pedidos_pendientes(cuantos: int) -> list[str]:
    elegidos = pendientes(cuantos)
    print(f"  pedidos_pendientes({cuantos}) devuelve {elegidos}")
    return elegidos


@tools.action("Busca en el registro del transportista la recogida de un pedido.")
def comprobar_recogida(pedido_id: str) -> str:
    textos = [f"{f['numero']} para el {f['fecha']}" for f in recogidas_de(pedido_id)]
    estado = " y ".join(textos) or "SIN RECOGIDA"
    print(f"  comprobar_recogida({pedido_id}) devuelve {estado}")
    return estado

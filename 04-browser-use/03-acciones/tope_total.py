from acciones import lanzar
from funciones import pendientes, tools

entregados = []


@tools.action("Pedidos en preparación sin recogida, del más antiguo al más nuevo.")
def pedidos_pendientes(cuantos: int) -> list[str]:
    libres = 3 - len(entregados)
    elegidos = [p for p in pendientes(cuantos + len(entregados)) if p not in entregados]
    elegidos = elegidos[: max(0, min(cuantos, libres))]
    entregados.extend(elegidos)
    print(f"  pedidos_pendientes({cuantos}) devuelve {elegidos}")
    return elegidos


lanzar(10)

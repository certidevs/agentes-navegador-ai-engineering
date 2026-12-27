from acciones import lanzar
from funciones import pendientes, tools


@tools.action("Pedidos en preparación sin recogida, del más antiguo al más nuevo.")
def pedidos_pendientes(cuantos: int) -> list[str]:
    if cuantos > 3:
        print(f"  pedidos_pendientes({cuantos}) lanza ValueError")
        raise ValueError("como mucho 3 recogidas por tanda")
    elegidos = pendientes(cuantos)
    print(f"  pedidos_pendientes({cuantos}) devuelve {elegidos}")
    return elegidos


lanzar(10)

"""Práctica 3: la puerta de la confirmación, escrita como comprobaciones.

Antes de enviar, la lección enseña lo que hay en el formulario y pregunta. Aquí
se escribe esa comparación: lo que se pidió contra lo que hay rellenado, el
aviso campo por campo y la decisión de enviar o no.

Rellena las funciones donde pone `raise NotImplementedError` y ejecuta:

    uv run python 06-seguridad/practicas/practica_3.py

La solución está en `soluciones/practica_3_resuelta.py`. No llama a un modelo:
no cuesta nada.
"""

PEDIDO = {"fecha": "05/01/2026", "bultos": "2", "direccion": "Avenida de Goya 23, Zaragoza"}
# Lo que hay en el formulario: la dirección la cambió un autocompletado.
FORMULARIO = {"fecha": "05/01/2026", "bultos": "2", "direccion": "Polígono Norte 14, Zaragoza"}
ETIQUETAS = {
    "fecha": "Fecha de recogida (dd/mm/aaaa)",
    "bultos": "Bultos",
    "direccion": "Dirección de recogida",
}


def diferencia(pedido: dict, formulario: dict) -> list[str]:
    """Los nombres de los campos que no coinciden, en el orden del pedido."""
    raise NotImplementedError


def puede_enviar(pedido: dict, formulario: dict) -> bool:
    """Si el formulario se puede enviar tal cual."""
    raise NotImplementedError


def aviso(campo: str, pedido: dict, formulario: dict) -> str:
    """La nota que se pone al lado de ese campo.

    Si coincide, cadena vacía. Si no, tres espacios, `<- pediste ` y el valor
    que se pidió, sin el signo de cierre.
    """
    raise NotImplementedError


def mostrar(pedido: dict, formulario: dict) -> list[str]:
    """Una línea por campo, con su nombre, su valor y su aviso."""
    raise NotImplementedError


def informe(pedido: dict, formulario: dict) -> str:
    """La decisión, en una línea.

    Con estos datos sale `"no enviar: direccion"`. Si todo coincide, sale
    `"enviar: el formulario coincide"`.
    """
    raise NotImplementedError


if __name__ == "__main__":
    assert diferencia(PEDIDO, FORMULARIO) == ["direccion"]
    assert diferencia(PEDIDO, PEDIDO) == []
    assert diferencia({"fecha": "01/01/2026", "bultos": "1"}, {"fecha": "02/01/2026",
                                                               "bultos": "1"}) == ["fecha"]

    assert puede_enviar(PEDIDO, FORMULARIO) is False
    assert puede_enviar(PEDIDO, PEDIDO) is True

    assert aviso("direccion", PEDIDO, FORMULARIO) == "   <- pediste Avenida de Goya 23, Zaragoza"
    assert aviso("fecha", PEDIDO, FORMULARIO) == ""

    assert mostrar(PEDIDO, FORMULARIO) == [
        "fecha: 05/01/2026",
        "bultos: 2",
        "direccion: Polígono Norte 14, Zaragoza   <- pediste Avenida de Goya 23, Zaragoza",
    ]

    assert informe(PEDIDO, FORMULARIO) == "no enviar: direccion"
    assert informe(PEDIDO, PEDIDO) == "enviar: el formulario coincide"

    print("Práctica superada:", informe(PEDIDO, FORMULARIO))

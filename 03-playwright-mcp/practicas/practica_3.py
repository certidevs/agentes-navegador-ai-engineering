"""Práctica 3: la sesión guardada en un fichero.

El módulo guarda las cookies del portal en un fichero para no volver a entrar.
Ese fichero caduca y hay que saberlo antes de entregarlo a un agente. Aquí se
revisa uno ya escrito, con sus fechas a mano, sin abrir el navegador.

Rellena las funciones donde pone `raise NotImplementedError` y ejecuta:

    uv run python 03-playwright-mcp/practicas/practica_3.py

La solución está en `soluciones/practica_3_resuelta.py`. No llama a un modelo:
no cuesta nada.
"""

# Un fichero de estado tal como lo guarda el navegador: una cookie de la sesión
# del navegador, la cookie del portal con su fecha de caducidad y un dato de
# almacenamiento local. El -1 quiere decir "caduca al cerrar".
SESION = {
    "cookies": [
        {"name": "cookies", "value": "1", "domain": "127.0.0.1", "path": "/",
         "expires": -1},
        {"name": "sesion", "value": "ficha-1", "domain": "127.0.0.1", "path": "/",
         "expires": 1767225600},
    ],
    "origins": [
        {"origin": "http://127.0.0.1:8931",
         "localStorage": [{"name": "vista", "value": "compacta"}]},
    ],
}
AHORA = 1767000000
DEMASIADO_TARDE = 1767225601


def vivas(estado: dict, ahora: int) -> list[str]:
    """Los nombres de las cookies que siguen valiendo, en el orden del fichero.

    Una cookie con `expires` de -1 o de 0 vive mientras dure el navegador, así
    que aquí siempre cuenta como viva.
    """
    raise NotImplementedError


def caducadas(estado: dict, ahora: int) -> list[str]:
    """Las que ya no valen por su fecha."""
    raise NotImplementedError


def sirve(estado: dict, ahora: int) -> bool:
    """Si conviene dárselo a un agente: hace falta la cookie `sesion` viva."""
    raise NotImplementedError


def origenes(estado: dict) -> list[str]:
    """Los orígenes que traen datos guardados, en orden."""
    raise NotImplementedError


def almacenado(estado: dict, origen: str) -> dict:
    """El almacenamiento local de ese origen, como un diccionario nombre y valor."""
    raise NotImplementedError


def argumentos(fichero: str) -> list[str]:
    """Las opciones para que el servidor cargue ese fichero sin conservar perfil."""
    raise NotImplementedError


def informe(estado: dict, ahora: int, fichero: str) -> str:
    """Una línea para decidir si se reutiliza el fichero.

    Con `SESION` y `AHORA` sale `"2 cookies, 2 vivas, 1 origen, la sesión sirve"`;
    con `DEMASIADO_TARDE` sale `"2 cookies, 1 viva, 1 origen, la sesión caducó"`.
    """
    raise NotImplementedError


if __name__ == "__main__":
    assert vivas(SESION, AHORA) == ["cookies", "sesion"]
    assert caducadas(SESION, AHORA) == []
    assert vivas(SESION, DEMASIADO_TARDE) == ["cookies"]
    assert caducadas(SESION, DEMASIADO_TARDE) == ["sesion"]

    assert sirve(SESION, AHORA) is True
    assert sirve(SESION, DEMASIADO_TARDE) is False
    assert sirve({"cookies": [], "origins": []}, AHORA) is False

    assert origenes(SESION) == ["http://127.0.0.1:8931"]
    assert almacenado(SESION, "http://127.0.0.1:8931") == {"vista": "compacta"}
    assert almacenado(SESION, "http://otro.origen") == {}

    assert argumentos("datos/sesion-portal.json") == [
        "--isolated", "--storage-state", "datos/sesion-portal.json",
    ]

    assert informe(SESION, AHORA, "datos/sesion-portal.json") == (
        "2 cookies, 2 vivas, 1 origen, la sesión sirve"
    )
    assert informe(SESION, DEMASIADO_TARDE, "datos/sesion-portal.json") == (
        "2 cookies, 1 viva, 1 origen, la sesión caducó"
    )

    print("Práctica superada:", informe(SESION, AHORA, "datos/sesion-portal.json"))

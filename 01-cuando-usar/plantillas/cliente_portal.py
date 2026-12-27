"""Un cliente HTTP para el portal, con reintentos, tiempo de espera y registro.

Listo para llevar a tu proyecto: la lección solo enseña a hacer una petición con
`urllib`. Aquí la misma petición, pero con lo que falta en un programa que se
ejecuta muchas veces:

* reintentos con espera creciente, para los fallos de red;
* un tiempo de espera en cada intento, para no quedarse colgado;
* registro de cada intento, con el código y los milisegundos;
* errores propios, para distinguir "no está" de "no responde".

Pruebas en `pruebas/test_cliente_portal.py`. No usan la red: inyectan un
transporte falso.

Uso con el portal arrancado:

    uv run python 01-cuando-usar/plantillas/cliente_portal.py
"""

from __future__ import annotations

import json
import logging
import time
import urllib.error
import urllib.request
from collections.abc import Callable
from dataclasses import dataclass, field

REGISTRO = logging.getLogger("portal")


class PortalError(Exception):
    """Algo ha fallado al hablar con el portal."""


class PortalNoDisponible(PortalError):
    """El portal no ha respondido después de todos los intentos."""


class EnvioNoEncontrado(PortalError):
    """El portal responde, pero no conoce ese código de envío."""


def transporte_urllib(direccion: str, espera: float) -> tuple[int, bytes]:
    """La petición de verdad. Devuelve el código y el cuerpo."""
    with urllib.request.urlopen(direccion, timeout=espera) as respuesta:
        return respuesta.status, respuesta.read()


@dataclass
class Cliente:
    """Habla con el portal y reintenta cuando la red falla.

    `transporte` recibe la dirección y el tiempo de espera, y devuelve el código
    y el cuerpo. Se puede cambiar para probar sin red.
    """

    base: str = "http://127.0.0.1:8931"
    intentos: int = 3
    espera: float = 2.0
    retroceso: float = 0.2
    transporte: Callable[[str, float], tuple[int, bytes]] = transporte_urllib
    reloj: Callable[[], float] = time.monotonic
    intentos_hechos: list[dict] = field(default_factory=list)

    def pedir(self, ruta: str) -> dict:
        """Pide `ruta` y devuelve su JSON. Reintenta los fallos de red."""
        direccion = f"{self.base}{ruta}"
        ultimo: Exception | None = None
        for intento in range(1, self.intentos + 1):
            inicio = self.reloj()
            try:
                codigo, cuerpo = self.transporte(direccion, self.espera)
            except urllib.error.HTTPError as error:
                # El portal contestó: un 404 no se reintenta, un 500 sí.
                self.intentos_hechos.append(
                    {"intento": intento, "ruta": ruta, "codigo": error.code,
                     "segundos": self.reloj() - inicio}
                )
                if error.code == 404:
                    raise EnvioNoEncontrado(ruta) from error
                ultimo = error
            except Exception as error:  # red caída, tiempo agotado, conexión cerrada
                self.intentos_hechos.append(
                    {"intento": intento, "ruta": ruta, "codigo": None,
                     "segundos": self.reloj() - inicio}
                )
                ultimo = error
            else:
                self.intentos_hechos.append(
                    {"intento": intento, "ruta": ruta, "codigo": codigo,
                     "segundos": self.reloj() - inicio}
                )
                if 200 <= codigo < 300:
                    return json.loads(cuerpo)
                ultimo = PortalError(f"El portal respondió {codigo} en {ruta}")
            if intento < self.intentos:
                time.sleep(self.retroceso * intento)
        raise PortalNoDisponible(f"{ruta}: {ultimo}")

    def estado_envio(self, codigo: str) -> dict:
        """La ficha de un envío por su API."""
        return self.pedir(f"/api/envios/{codigo}")

    def consultar(self, codigos: list[str]) -> dict[str, str]:
        """El estado de cada código. Los que no están vienen con `None`."""
        estados: dict[str, str | None] = {}
        for codigo in codigos:
            try:
                estados[codigo] = self.estado_envio(codigo)["estado"]
            except EnvioNoEncontrado:
                estados[codigo] = None
        return estados


def cliente_de_pruebas() -> Cliente:
    """Un cliente con poco tiempo de espera, para probar sin demoras."""
    return Cliente(espera=0.5, retroceso=0.0)


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO, format="%(message)s")
    cliente = cliente_de_pruebas()
    try:
        print(cliente.estado_envio("BR-24077"))
        print(cliente.consultar(["BR-24011", "BR-99999"]))
    except PortalError as error:
        print("El portal no responde. Arráncalo con:")
        print("  uv run python datos/portal/servidor.py 8931")
        print(error)
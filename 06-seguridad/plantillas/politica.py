"""La política de una ejecución de agente, leída de un fichero y aplicada paso a paso.

Las lecciones llevan la política dentro del script. Aquí está en un fichero y
separa dos cosas: decidir si un paso se puede dar, y escribir el parte de lo que
se decidió. Así la política se puede revisar en un commit y el parte se adjunta
al informe.

    uv run python 06-seguridad/plantillas/politica.py politica.json
"""

from __future__ import annotations

import json
import time
from dataclasses import dataclass, field
from pathlib import Path
from urllib.parse import urlsplit

@dataclass
class Politica:
    """Lo que una ejecución de agente tiene autorizado."""

    direcciones: list[str] = field(default_factory=list)
    acciones: list[str] = field(default_factory=list)
    descargas: bool = False
    sesion: str = "nueva"
    pasos: int = 8
    segundos: float = 60.0

    @classmethod
    def leer(cls, ruta: str | Path) -> Politica:
        """La política de un fichero JSON."""
        datos = json.loads(Path(ruta).read_text(encoding="utf-8"))
        desconocidas = set(datos) - set(cls.__dataclass_fields__)
        if desconocidas:
            raise ValueError(f"Claves que la política no conoce: {sorted(desconocidas)}")
        return cls(**datos)


@dataclass
class Decision:
    """Lo que se decidió con un paso, para el parte."""

    regla: str
    intento: str
    resultado: str


def origen_de(url: str) -> str:
    """El esquema y el host de una dirección, sin la ruta."""
    partes = urlsplit(url)
    return f"{partes.scheme}://{partes.netloc}" if partes.scheme else ""


def revisar(politica: Politica, url: str) -> str:
    """Si esa dirección está autorizada."""
    if origen_de(url) in politica.direcciones:
        return "permitida"
    return "bloqueada: fuera de la lista"


def accion(politica: Politica, nombre: str) -> str:
    """Si esa herramienta está autorizada."""
    if nombre in politica.acciones:
        return "permitida"
    return "denegada: no está en la política"


def descarga(politica: Politica) -> bool:
    """Si se pueden guardar ficheros."""
    return politica.descargas


def reloj(politica: Politica, inicio: float, paso: int, ahora: float | None = None) -> str:
    """Si el paso cabe todavía dentro del tope de pasos y de segundos."""
    if paso > politica.pasos:
        return f"parada tras {paso - 1} pasos, por el máximo de pasos"
    transcurrido = (ahora if ahora is not None else time.monotonic()) - inicio
    if transcurrido > politica.segundos:
        return f"parada tras {paso - 1} pasos, por el máximo de tiempo"
    return "sigue"


def parte(decisiones: list[Decision], ruta: str | Path) -> Path:
    """El parte en dos formatos: una línea JSON por decisión y una tabla."""
    destino = Path(ruta)
    destino.write_text(
        "".join(json.dumps(d.__dict__, ensure_ascii=False) + "\n" for d in decisiones),
        encoding="utf-8",
    )
    filas = ["| Regla | Intento | Resultado |", "|---|---|---|"]
    filas += [f"| {d.regla} | {d.intento} | {d.resultado} |" for d in decisiones]
    (destino.parent / "parte.md").write_text("\n".join(filas) + "\n", encoding="utf-8")
    return destino


def main() -> None:
    """Un ejemplo: la política del módulo y seis decisiones escritas a mano."""
    import sys

    por_defecto = Path(__file__).resolve().parents[1] / "04-acotar" / "politica.json"
    ruta = sys.argv[1] if len(sys.argv) > 1 else por_defecto
    politica = Politica.leer(ruta)
    decisiones = [
        Decision("direcciones", "abrir una web ajena",
                 revisar(politica, "http://127.0.0.1:9999/")),
        Decision("direcciones", "abrir el portal", revisar(politica, politica.direcciones[0] + "/panel")),
        Decision("acciones", "pedir una recogida", accion(politica, "solicitar_recogida")),
        Decision("acciones", "leer un envío", accion(politica, "leer_envio")),
        Decision("descargas", "bajar el albarán", "permitida" if descarga(politica) else "rechazada"),
        Decision("pasos", "un agente que no para",
                 reloj(politica, time.monotonic() - 999, politica.pasos + 1)),
    ]
    salida = parte(decisiones, Path("salidas") / "intentos.jsonl")
    print(salida.read_text(encoding="utf-8"))


if __name__ == "__main__":
    main()

"""Evaluar una tarea de agente muchas veces y escribir su informe.

La lección compara dos variantes a mano. Aquí la comparación está separada de
la ejecución: tú le pasas los intentos ya medidos y este módulo calcula las
tasas y escribe el informe en markdown, listo para adjuntar a un commit.

    uv run python 04-browser-use/plantillas/evaluar_agente.py

No llama a un modelo ni abre un navegador: no cuesta nada.
"""

from __future__ import annotations

import json
import statistics
from dataclasses import asdict, dataclass
from pathlib import Path


@dataclass
class Intento:
    """Lo que se mide de una ejecución de la tarea."""

    variante: str
    numero: int
    pasos: int
    segundos: float
    coste: float | None
    verificado: bool


def medir(intentos: list[Intento]) -> dict[str, dict]:
    """Las cifras de cada variante, con sus filas en el mismo orden."""
    cifras = {}
    for intento in intentos:
        grupo = cifras.setdefault(intento.variante, {
            "intentos": 0, "aciertos": 0, "pasos": [], "segundos": [], "coste": [],
        })
        grupo["intentos"] += 1
        grupo["aciertos"] += bool(intento.verificado)
        grupo["pasos"].append(intento.pasos)
        grupo["segundos"].append(intento.segundos)
        if intento.coste is not None:
            grupo["coste"].append(intento.coste)
    for grupo in cifras.values():
        grupo["tasa"] = grupo["aciertos"] / grupo["intentos"]
        grupo["pasos_medios"] = statistics.median(grupo["pasos"])
        grupo["segundos_medianos"] = statistics.median(grupo["segundos"])
        grupo["coste_total"] = sum(grupo["coste"])
        grupo["con_coste"] = bool(grupo["coste"])
        grupo["coste_por_acierto"] = (
            grupo["coste_total"] / grupo["aciertos"]
            if grupo["aciertos"] and grupo["con_coste"]
            else None
        )
        del grupo["pasos"], grupo["segundos"], grupo["coste"]
    return cifras


def informe(cifras: dict[str, dict]) -> str:
    """Una tabla en markdown, una fila por variante."""
    lineas = [
        "| Variante | Intentos | Aciertos | Tasa | Pasos medianos | Segundos medianos | Coste | USD por acierto |",
        "|---|---|---|---|---|---|---|---|",
    ]
    for variante in sorted(cifras):
        grupo = cifras[variante]
        coste = f"{grupo['coste_total']:.4f}" if grupo["con_coste"] else "sin dato"
        por_acierto = (
            f"{grupo['coste_por_acierto']:.4f}"
            if grupo["coste_por_acierto"] is not None
            else "no calculable"
        )
        lineas.append(
            f"| {variante} | {grupo['intentos']} | {grupo['aciertos']} |"
            f" {grupo['tasa']:.0%} | {grupo['pasos_medios']:.0f} |"
            f" {grupo['segundos_medianos']:.1f} | {coste} | {por_acierto} |"
        )
    return "\n".join(lineas) + "\n"


def guardar(intentos: list[Intento], ruta: str | Path) -> Path:
    """Los intentos, uno por línea, para volver a consultarlos luego."""
    destino = Path(ruta)
    destino.parent.mkdir(parents=True, exist_ok=True)
    destino.write_text(
        "".join(json.dumps(asdict(i), ensure_ascii=False) + "\n" for i in intentos),
        encoding="utf-8",
    )
    return destino


def ejemplo() -> list[Intento]:
    """Ocho intentos de dos variantes, para ver el informe sin gastar saldo."""
    filas = []
    for numero in range(1, 5):
        filas.append(Intento("base", numero, 12, 41.0 + numero, 0.0031, numero != 4))
        filas.append(Intento("revisar_fecha", numero, 13, 44.0 + numero, 0.0033, True))
    return filas


if __name__ == "__main__":
    intentos = ejemplo()
    print(informe(medir(intentos)))
    print("Guardado en", guardar(intentos, Path("salidas/intentos.jsonl")))

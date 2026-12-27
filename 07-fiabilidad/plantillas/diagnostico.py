"""Diagnóstico de un fallo de una ejecución de agente, a partir de sus pasos.

Las lecciones enseñan a mirar el registro cuando algo falla. Aquí esa mirada es
un módulo: le das los pasos con su duración y su resultado, y devuelve la causa
más probable, el cambio que conviene hacer y un parte en tabla para adjuntar al
informe.

    uv run python 07-fiabilidad/plantillas/diagnostico.py

No llama a un modelo ni abre un navegador: no cuesta nada.
"""

from __future__ import annotations

import json
from dataclasses import dataclass
from pathlib import Path

# Segundos a partir de los cuales una llamada ya se considera lenta.
UMBRAL_RED = 2.0
# Segundos de espera de más antes de decir que la espera es corta.
UMBRAL_ESPERA = 1.5

CAMBIOS = {
    "datos": "comprobar qué escribió el portal antes de comparar",
    "localizador": "apuntar por rol y nombre, no por la posición",
    "red": "retardar la prueba en el entorno o subir el tiempo de espera",
    "espera": "esperar el estado que escribe la página, no un rato fijo",
    "sin causa": "añadir un paso anotado para ver dónde se para",
    "ninguna": "nada que cambiar",
}


@dataclass
class Paso:
    """Un paso de la ejecución, tal como quedó anotado."""

    nombre: str
    segundos: float
    ok: bool
    detalle: str = ""


def lentos(pasos: list[Paso]) -> list[Paso]:
    """Los pasos que tardaron más de lo normal."""
    return [p for p in pasos if p.segundos > UMBRAL_RED]


def rotos(pasos: list[Paso]) -> list[Paso]:
    """Los pasos que no llegaron a buen fin."""
    return [p for p in pasos if not p.ok]


def clasificar(pasos: list[Paso]) -> str:
    """La causa más probable, en este orden.

    `"datos"` si el último paso falló con un mensaje que habla de valores;
    `"localizador"` si falló buscando un elemento; `"red"` si hay un paso lento
    antes del que falló; `"espera"` si el paso que falló quedó corto de tiempo;
    `"ninguna"` si todo fue bien.
    """
    malos = rotos(pasos)
    if not malos:
        return "ninguna"
    ultimo = malos[-1]
    texto = ultimo.detalle.casefold()
    if "valor" in texto or "contenido" in texto or "esquema" in texto:
        return "datos"
    if "no encontró" in texto or "localizador" in texto or "esperando a" in texto:
        return "localizador"
    if any(p.segundos > UMBRAL_RED for p in pasos[: pasos.index(ultimo)]):
        return "red"
    if ultimo.segundos >= UMBRAL_ESPERA or "tiempo" in texto:
        return "espera"
    return "sin causa"


def cambio(causa: str) -> str:
    """El cambio que conviene hacer con esa causa."""
    return CAMBIOS[causa]


def resumen(pasos: list[Paso]) -> dict:
    """Las cifras de la ejecución, para el parte."""
    return {
        "pasos": len(pasos),
        "fallidos": len(rotos(pasos)),
        "lentos": len(lentos(pasos)),
        "segundos": round(sum(p.segundos for p in pasos), 2),
        "causa": clasificar(pasos),
    }


def informe(pasos: list[Paso]) -> str:
    """Una tabla en markdown, una fila por paso y una línea de diagnóstico."""
    lineas = ["| Paso | Segundos | Resultado | Detalle |", "|---|---|---|---|"]
    for paso in pasos:
        lineas.append(
            f"| {paso.nombre} | {paso.segundos:.1f} | {'sí' if paso.ok else 'no'} |"
            f" {paso.detalle or '-'} |"
        )
    causa = clasificar(pasos)
    lineas += ["", f"Causa probable: {causa}.", f"Cambio: {cambio(causa)}."]
    return "\n".join(lineas) + "\n"


def guardar(pasos: list[Paso], ruta: str | Path) -> Path:
    """Los pasos, uno por línea, para volver a consultarlos."""
    destino = Path(ruta)
    destino.parent.mkdir(parents=True, exist_ok=True)
    datos = [paso.__dict__ for paso in pasos]
    destino.write_text(
        "".join(json.dumps(dato, ensure_ascii=False) + "\n" for dato in datos),
        encoding="utf-8",
    )
    return destino


def ejemplo() -> list[Paso]:
    """Una ejecución con la API lenta y una espera corta detrás."""
    return [
        Paso("abrir el portal", 0.8, True),
        Paso("consultar el envío", 3.4, True, "la API tardó"),
        Paso("leer el estado", 1.6, False, "el estado no llegó a tiempo"),
    ]


if __name__ == "__main__":
    pasos = ejemplo()
    print(informe(pasos))
    print("Resumen:", resumen(pasos))

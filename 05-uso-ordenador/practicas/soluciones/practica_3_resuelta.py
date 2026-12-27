"""Solución de la práctica 3: la evidencia de lo que ejecutó el agente.

    uv run python 05-uso-ordenador/practicas/soluciones/practica_3_resuelta.py
"""

import sys
from html import escape
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from practica_3 import (  # noqa: E402
    ACCIONES,
    escapa,
    informe,
    par,
    pagina,
    registradas,
)


def escapa(texto):
    return escape(texto, quote=True)


def par(datos):
    antes, despues = escapa(datos["antes"]), escapa(datos["despues"])
    return (
        f'<figure><figcaption>Antes</figcaption>'
        f'<img class="antes" src="{antes}" '
        f'alt="Página antes de la acción {datos["numero"]}"></figure>\n'
        f'<figure><figcaption>Despues</figcaption>'
        f'<img class="despues" src="{despues}" '
        f'alt="Página después de la acción {datos["numero"]}"></figure>'
    )


def pagina(acciones):
    secciones = "\n".join(
        f"<h2>Acción {escapa(str(d['numero']))}: {escapa(d['titulo'])}</h2>\n"
        f"<p>{escapa(d['resultado'])}</p>\n{par(d)}"
        for d in acciones
    )
    return (
        "<!doctype html>\n"
        '<html lang="es">\n'
        f"<title>{len(acciones)} acciones registradas</title>\n"
        f"<main>\n{secciones}\n</main>\n</html>\n"
    )


def registradas(acciones):
    return [f"{d['numero']} {d['resultado']}" for d in acciones]


def informe(acciones):
    aceptadas = sum(d["resultado"].startswith("ACEPTADA") for d in acciones)
    rechazadas = len(acciones) - aceptadas
    return (
        f"{len(acciones)} acciones registradas: "
        f"{aceptadas} aceptada, {rechazadas} rechazada"
    )


if __name__ == "__main__":
    assert escapa("Av. Monte 12") == "Av. Monte 12"
    assert escapa('<b>"x"</b>') == "&lt;b&gt;&quot;x&quot;&lt;/b&gt;"
    assert "<" not in escapa("<script>")

    par_uno = par(ACCIONES[0])
    assert "Antes" in par_uno and "Despues" in par_uno
    assert 'src="accion-01-antes.png"' in par_uno
    assert par_uno.count("<figure") == 2
    par_dos = par(ACCIONES[1])
    assert par_dos.count("<figure") == 2

    texto = pagina(ACCIONES)
    assert "<script>" not in texto
    assert "&lt;script&gt;" in texto
    assert texto.startswith("<!doctype html>")
    assert '<html lang="es">' in texto
    assert "2 acciones" in texto
    assert texto.count("<figure") == 4

    assert registradas(ACCIONES) == [
        "1 RECHAZADA: clic fuera de la ventana", "2 ACEPTADA: clic",
    ]

    assert informe(ACCIONES) == "2 acciones registradas: 1 aceptada, 1 rechazada"

    print("Práctica superada:", informe(ACCIONES))

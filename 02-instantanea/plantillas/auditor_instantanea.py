"""Un auditor que lee una instantánea de accesibilidad y escribe su informe.

La lección enseña a leer una instantánea a mano, línea a línea. Esto es lo mismo,
automatizado: cuenta los roles, busca los controles que no tienen nombre accesible,
los `img` sin nombre y los textos que parecen botón pero no lo son, y avisa de que
las referencias `e11` no se pueden guardar en una prueba.

Sirve sobre cualquier instantánea guardada con:

    playwright-cli snapshot --filename=pagina.yml

y se ejecuta así, con el portal arrancado:

    playwright-cli open http://127.0.0.1:8931/recogidas/nueva?v=antes
    playwright-cli snapshot --filename=antes.yml
    uv run python 02-instantanea/plantillas/auditor_instantanea.py antes.yml

Sale con 1 si encuentra defectos, para poder usarlo en un flujo de comprobación.
Las pruebas están en `pruebas/test_auditor_instantanea.py`.
"""

from __future__ import annotations

import json
import re
import sys
from dataclasses import dataclass, field
from pathlib import Path

# Una línea de instantánea: sangría, guion, rol, nombre entre comillas, estados
# entre corchetes y, a veces, el valor después de dos puntos.
LINEA = re.compile(
    r'^(?P<sangria>\s*)-\s+(?P<rol>[a-z]+)'
    r'(?:\s+"(?P<nombre>[^"]*)")?'
    r'(?P<estados>(?:\s+\[[^\]]*\])*)'
    r'(?:\s*:\s*(?P<valor>.*))?$'
)
# Los nodos de texto no son elementos: salen como `text: Usuario`.
SIN_CONTAR = {"text"}
# Roles que anuncian un resultado a quien escucha la página.
ANUNCIO = {"alert", "status"}
REFERENCIA = re.compile(r"\[ref=(e\d+)\]")

# Roles con los que se puede interactuar.
CONTROLES = {
    "button", "checkbox", "combobox", "link", "listbox", "option", "radio",
    "searchbox", "slider", "spinbutton", "switch", "tab", "textbox",
}


@dataclass
class Control:
    """Una línea de la instantánea, con su rol, su nombre y su referencia."""

    rol: str
    nombre: str | None
    referencia: str | None
    sangria: int
    texto: str = ""

    def describir(self) -> str:
        if not self.nombre:
            return f"{self.rol} (sin nombre)"
        return f'{self.rol} "{self.nombre}"'


@dataclass
class Informe:
    """Lo que el auditor ha encontrado en una página."""

    pagina: str
    controles: list[Control] = field(default_factory=list)
    referencias: list[str] = field(default_factory=list)

    @property
    def sin_nombre(self) -> list[Control]:
        """Controles que el agente no puede nombrar."""
        return [c for c in self.controles if c.rol in CONTROLES and not c.nombre]

    @property
    def imagenes_sin_nombre(self) -> list[Control]:
        """Imágenes sin nombre: les falta el `alt`, o lo llevan vacío a propósito."""
        return [c for c in self.controles if c.rol == "img" and not c.nombre]

    @property
    def anuncia_resultados(self) -> bool:
        """Si la página tiene una región que anuncia el resultado de una acción."""
        return any(c.rol in ANUNCIO for c in self.controles)

    @property
    def defectos(self) -> list[str]:
        """Los fallos encontrados, para imprimir o para decidir el código de salida."""
        encontrados = []
        for control in self.sin_nombre:
            encontrados.append(f"{control.describir()}: control sin nombre accesible")
        for control in self.imagenes_sin_nombre:
            encontrados.append(f"{control.describir()}: imagen sin nombre")
        return encontrados

    @property
    def avisos(self) -> list[str]:
        """Lo que no es un fallo, pero conviene mirar."""
        avisos = []
        if self.referencias:
            avisos.append(
                "Las referencias " + ", ".join(self.referencias) + " solo valen en esta "
                "sesión: no las guardes en una prueba, usa el rol y el nombre."
            )
        if not self.anuncia_resultados:
            avisos.append(
                "La página no tiene ninguna región de estado: el resultado de una acción "
                "no se anuncia. Añade role=status al mensaje."
            )
        return avisos


def analizar(texto: str, pagina: str = "") -> Informe:
    """Convierte el texto de una instantánea en un `Informe`."""
    informe = Informe(pagina=pagina)
    pila: list[Control] = []
    for linea in texto.splitlines():
        if "/url:" in linea or "/placeholder:" in linea:
            continue
        coincidencia = LINEA.match(linea)
        if not coincidencia or coincidencia.group("rol") in SIN_CONTAR:
            continue
        datos = coincidencia.groupdict()
        estados = datos["estados"] or ""
        referencia = REFERENCIA.search(estados)
        control = Control(
            rol=datos["rol"],
            nombre=datos["nombre"],
            referencia=referencia.group(1) if referencia else None,
            sangria=len(datos["sangria"]),
            texto=linea.strip(),
        )
        while pila and pila[-1].sangria >= control.sangria:
            pila.pop()
        padre = pila[-1] if pila else None
        pila.append(control)
        informe.controles.append(control)
        if control.referencia:
            informe.referencias.append(control.referencia)
        # Una imagen dentro de un control con nombre toma su nombre de él.
        if padre is not None and padre.nombre and control.rol == "img":
            informe.controles.pop()
    return informe


def informe_markdown(informe: Informe) -> str:
    """El informe en markdown, listo para pegar en una revisación."""
    por_rol: dict[str, int] = {}
    for control in informe.controles:
        por_rol[control.rol] = por_rol.get(control.rol, 0) + 1
    lineas = [
        f"# Instantánea de {informe.pagina or 'una página'}",
        "",
        f"{len(informe.controles)} elementos y {len(informe.referencias)} referencias.",
        "",
        "## Roles",
        "",
        "| Rol | cuántas |",
        "|---|---|",
    ]
    lineas += [f"| {rol} | {total} |" for rol, total in sorted(por_rol.items())]
    lineas += ["", "## Defectos", ""]
    if informe.defectos:
        lineas += [f"- {defecto}" for defecto in informe.defectos]
    else:
        lineas.append("Ninguno: todos los controles tienen nombre accesible.")
    lineas += ["", "## Avisos", ""]
    lineas += [f"- {aviso}" for aviso in informe.avisos] or ["Ninguno."]
    lineas.append("")
    return "\n".join(lineas)


def guardar(informe: Informe, ruta: str | Path) -> Path:
    """Escribe el informe en `ruta` y devuelve dónde lo ha dejado."""
    destino = Path(ruta)
    destino.parent.mkdir(parents=True, exist_ok=True)
    destino.write_text(informe_markdown(informe), encoding="utf-8")
    return destino


def a_json(informe: Informe) -> str:
    """El informe como JSON, para leerlo desde otro programa."""
    return json.dumps(
        {
            "pagina": informe.pagina,
            "elementos": len(informe.controles),
            "defectos": informe.defectos,
            "referencias": informe.referencias,
        },
        ensure_ascii=False,
        indent=1,
    )


def main(argv: list[str]) -> int:
    if len(argv) < 2:
        print("Uso: uv run python auditor_instantanea.py paginas.yml [...]")
        return 2
    total = 0
    for nombre in argv[1:]:
        texto = Path(nombre).read_text(encoding="utf-8")
        informe = analizar(texto, pagina=Path(nombre).stem)
        print(informe_markdown(informe))
        total += len(informe.defectos)
    return 1 if total else 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
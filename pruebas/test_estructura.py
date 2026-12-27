"""El repositorio en sí: sus ficheros, sus tablas y su texto."""

from __future__ import annotations

import ast
import json
import re
from pathlib import Path

# Las cadenas que no deben aparecer se escriben troceadas para que este fichero
# no contenga ellas mismas: se comprueba el repositorio entero contra esta lista.
PROHIBIDO = [
    "/" + "Users" + "/",
    "@" + "gmail",
    "sk-" + "ant",
    "sk-" + "proj",
]
SIGNOS = ["\u2014", "\u00ab", "\u00bb", "\u2026"]
SUFIVOS = {".md", ".py", ".yml", ".toml", ".json", ".sh", ".ipynb"}


def todos(sufijo="*"):
    return sorted(ruta for ruta in RAIZ.glob(f"**/*{sufijo}") if ".venv" not in ruta.parts)


def modulos():
    return [
        ruta
        for ruta in sorted(RAIZ.iterdir())
        if ruta.is_dir() and re.fullmatch(r"\d\d-[a-z-]+", ruta.name)
    ]


RAIZ = Path(__file__).resolve().parents[1]


def test_cada_modulo_tiene_su_readme_y_su_chuleta():
    carpetas = modulos()
    # Un número por módulo del itinerario: el repositorio no se queda a medias.
    assert len(carpetas) == 7, f"Faltan módulos: solo hay {len(carpetas)}"
    for modulo in carpetas:
        assert (modulo / "README.md").exists()
        assert (modulo / "chuleta.md").exists(), f"Falta la chuleta de {modulo.name}"
        assert (modulo / "practicas" / "README.md").exists()
        for leccion in sorted(ruta for ruta in modulo.iterdir() if ruta.is_dir()):
            assert (leccion / "README.md").exists(), f"Falta el README de {leccion}"


def test_cada_carpeta_sale_en_el_readme_de_su_modulo():
    for modulo in modulos():
        readme = (modulo / "README.md").read_text(encoding="utf-8")
        for carpeta in sorted(ruta for ruta in modulo.iterdir() if ruta.is_dir()):
            assert carpeta.name in readme, f"El README de {modulo.name} no menciona {carpeta.name}"


def test_los_enlaces_relativos_de_los_readme_existen():
    enlace = re.compile(r"\]\((?!https?:)([^)#]+)\)")
    for readme in todos(".md"):
        texto = readme.read_text(encoding="utf-8")
        for destino in enlace.findall(texto):
            ruta = (readme.parent / destino).resolve()
            assert ruta.exists(), f"{readme.name}: el enlace {destino} no lleva a ningún sitio"


def test_nada_interno_ni_datos_personales():
    for ruta in todos():
        if ruta.suffix not in SUFIVOS:
            continue
        texto = ruta.read_text(encoding="utf-8", errors="ignore")
        for patron in PROHIBIDO:
            assert patron not in texto, f"{ruta.name}: contiene {patron!r}"


def test_los_textos_usan_espanol_de_aqui():
    for ruta in todos(".md"):
        texto = ruta.read_text(encoding="utf-8")
        for signo in SIGNOS:
            assert signo not in texto, f"{ruta.name}: contiene {signo!r}"


def test_los_cuadernos_se_suben_sin_salidas():
    for cuaderno in todos(".ipynb"):
        datos = json.loads(cuaderno.read_text(encoding="utf-8"))
        for celda in datos["cells"]:
            if celda["cell_type"] == "code":
                assert celda["outputs"] == [], f"{cuaderno.name}: tiene salidas guardadas"
                assert celda["execution_count"] is None


def test_los_cuadernos_son_validos():
    import nbformat

    for cuaderno in todos(".ipynb"):
        nbformat.validate(nbformat.read(str(cuaderno), as_version=4))


def test_todo_el_codigo_compila():
    for script in todos(".py"):
        compile(script.read_text(encoding="utf-8"), str(script), "exec")
    for cuaderno in todos(".ipynb"):
        datos = json.loads(cuaderno.read_text(encoding="utf-8"))
        for indice, celda in enumerate(datos["cells"]):
            if celda["cell_type"] != "code":
                continue
            fuente = "".join(celda["source"])
            try:
                compile(fuente, f"{cuaderno.name}:{indice}", "exec")
            except SyntaxError:
                # Las celdas de un cuaderno se ejecutan dentro de un bucle
                # asíncrono, así que pueden llevar await suelto.
                ast.parse(fuente, feature_version=(3, 12))


def test_los_retos_evaluables_no_estan_copiados():
    for ruta in todos("*"):
        assert not ruta.name.startswith("ejercicios-"), "Los retos evaluables van en el campus"


def test_los_datos_y_la_clave_quedan_fuera_del_repositorio():
    ignorado = (RAIZ / ".gitignore").read_text(encoding="utf-8")
    for patron in ["datos/*.zip", "datos/portal/", ".env", "*.png"]:
        assert patron in ignorado, f".gitignore no deja fuera {patron}"
    assert ".env" in (RAIZ / ".env.example").read_text(encoding="utf-8")
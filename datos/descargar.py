"""Descarga el portal de práctica del curso y lo deja en datos/portal/.

Uso, desde la carpeta del repositorio:

    uv run python datos/descargar.py

Baja portal-cumbre.zip, lo descomprime y copia `servidor.py` y su `LEEME.txt`
en esta carpeta, dentro de `portal/`. Si ya están, no vuelve a bajar nada. El
portal es una copia de práctica de un transportista que no existe: no tiene
datos reales ni cuentas de nadie.
"""

import shutil
import sys
import tempfile
import urllib.request
import zipfile
from pathlib import Path

URL = "https://files.certidevs.com/downloads/ba1885a46e6ceef1/portal-cumbre.zip"
AQUI = Path(__file__).resolve().parent
ZIP = AQUI / "portal-cumbre.zip"
PORTAL = AQUI / "portal"
FICHEROS = ["servidor.py", "LEEME.txt"]


def descargar() -> None:
    """Baja el zip si todavía no está."""
    if ZIP.exists():
        print(f"Ya está descargado: {ZIP.name}")
        return
    print("Descargando portal-cumbre.zip...")
    with urllib.request.urlopen(URL) as respuesta, ZIP.open("wb") as destino:
        shutil.copyfileobj(respuesta, destino)


def descomprimir() -> None:
    """Copia el portal del zip a datos/portal/."""
    PORTAL.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory() as temporal:
        with zipfile.ZipFile(ZIP) as archivo:
            archivo.extractall(temporal)
        origen = Path(temporal) / "navegador"
        if not origen.is_dir():
            sys.exit("El zip no contiene la carpeta navegador: revisa la descarga.")
        for nombre in FICHEROS:
            fichero = origen / nombre
            if not fichero.exists():
                sys.exit(f"El zip no contiene {nombre}: revisa la descarga.")
            shutil.copyfile(fichero, PORTAL / nombre)
            print(f"  datos/portal/{nombre}")


def comprobar() -> None:
    """Avisa si falta algo."""
    faltan = [nombre for nombre in FICHEROS if not (PORTAL / nombre).exists()]
    if faltan:
        sys.exit("Faltan ficheros del portal: " + ", ".join(faltan))
    print(f"Listo: el portal está en {PORTAL.relative_to(AQUI.parent)}/")
    print("Arráncalo desde la carpeta del repositorio con:")
    print(f"  uv run python datos/portal/servidor.py 8931")


if __name__ == "__main__":
    descargar()
    descomprimir()
    comprobar()
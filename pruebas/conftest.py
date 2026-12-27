"""Utilidades que comparten las pruebas del repositorio."""

from __future__ import annotations

import os
import shutil
import socket
import subprocess
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

import pytest

RAIZ = Path(__file__).resolve().parents[1]
PORTAL = RAIZ / "datos" / "portal" / "servidor.py"
# El puerto al que apuntan los programas de las lecciones.
PUERTO_FIJO = 8931


def _puerto_libre() -> int:
    with socket.socket() as sock:
        sock.bind(("127.0.0.1", 0))
        return sock.getsockname()[1]


def esperar_portal(base: str, proceso: subprocess.Popen, limite: float = 30.0) -> None:
    """Espera a que el portal responda y se queja si muere antes."""
    deadline = time.monotonic() + limite
    while time.monotonic() < deadline:
        if proceso.poll() is not None:
            raise RuntimeError(f"El portal ha terminado con código {proceso.returncode}")
        try:
            with urllib.request.urlopen(base + "/entrar", timeout=1) as respuesta:
                if respuesta.status == 200:
                    return
        except (urllib.error.URLError, TimeoutError, ConnectionError):
            time.sleep(0.2)
    raise RuntimeError(f"El portal no arrancó en {base}")


@pytest.fixture(scope="session")
def portal():
    """Arranca el portal de práctica en un puerto libre y da su dirección."""
    if not PORTAL.exists():
        pytest.skip("Falta el portal: ejecuta uv run python datos/descargar.py")
    puerto = _puerto_libre()
    base = f"http://127.0.0.1:{puerto}"
    proceso = subprocess.Popen(
        [sys.executable, str(PORTAL), str(puerto)],
        cwd=str(PORTAL.parent),
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )
    try:
        esperar_portal(base, proceso)
        yield base
    finally:
        proceso.terminate()
        proceso.wait(timeout=10)


def puerto_de(base: str) -> int:
    """El puerto de una dirección como `http://127.0.0.1:8931`."""
    return int(base.rsplit(":", 1)[1])


def carpeta_temporal(destino: Path, carpeta: Path, puerto: int) -> Path:
    """Copia la carpeta de un programa a un sitio temporal y le escribe su `.puerto`.

    Los programas de las lecciones hacen su trabajo al importarse, así que las
    pruebas no los importan: los compilan y los ejecutan desde una copia suya.
    """
    copia = destino / carpeta.name
    shutil.copytree(carpeta, copia)
    (copia / ".puerto").write_text(str(puerto), encoding="utf-8")
    return copia


@pytest.fixture(scope="session")
def portal_fijo():
    """El portal en el puerto que usan los programas de las lecciones.

    Algunos programas de lección apuntan al 8931 sin pedirlo. Si el puerto ya lo
    tiene otro proceso, la prueba se salta en vez de mirar el portal de otro.
    """
    if not PORTAL.exists():
        pytest.skip("Falta el portal: ejecuta uv run python datos/descargar.py")
    with socket.socket() as comprobador:
        if comprobador.connect_ex(("127.0.0.1", PUERTO_FIJO)) == 0:
            pytest.skip(f"El puerto {PUERTO_FIJO} ya lo tiene otro proceso")
    base = f"http://127.0.0.1:{PUERTO_FIJO}"
    proceso = subprocess.Popen(
        [sys.executable, str(PORTAL), str(PUERTO_FIJO)],
        cwd=str(PORTAL.parent),
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )
    try:
        esperar_portal(base, proceso)
        yield base
    finally:
        proceso.terminate()
        proceso.wait(timeout=10)


@pytest.fixture(scope="session")
def navegador_instalado() -> bool:
    """Si hay Chromium para las pruebas que abren un navegador."""
    if shutil.which("chromium") or shutil.which("google-chrome"):
        return True
    return Path.home().joinpath("Library/Caches/ms-playwright").exists() or os.environ.get(
        "PLAYWRIGHT_BROWSERS_PATH", ""
    ) != ""


@pytest.fixture(scope="session")
def python() -> str:
    """El intérprete del entorno, para ejecutar los scripts del repositorio."""
    return sys.executable
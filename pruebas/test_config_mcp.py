"""La configuración del servidor de Playwright MCP, sin abrir el navegador."""

from __future__ import annotations

import json
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RAIZ / "03-playwright-mcp" / "plantillas"))

from config_mcp import (  # noqa: E402
    PELIGROSAS,
    Configuracion,
    a_json,
    a_toml,
    argumentos,
    revisar,
)


def test_los_argumentos_van_en_el_orden_esperado():
    config = Configuracion(
        aislado=True,
        viewport="1280x720",
        origenes=["http://127.0.0.1:8931", "http://127.0.0.1:8932"],
        capacidades=["storage"],
    )
    args = argumentos(config)
    assert args[:2] == ["-y", "@playwright/mcp@latest"]
    assert "--isolated" in args
    assert args[args.index("--viewport-size") + 1] == "1280x720"
    assert args[args.index("--allowed-origins") + 1] == (
        "http://127.0.0.1:8931;http://127.0.0.1:8932"
    )
    assert "--caps=storage" in args


def test_sin_opciones_de_mas_no_se_escriben():
    args = argumentos(Configuracion(aislado=False, origenes=[]))
    for opcion in ("--isolated", "--user-data-dir", "--storage-state",
                   "--allowed-origins", "--caps"):
        assert opcion not in args


def test_el_json_declarar_el_servidor_es_valido():
    ficha = a_json(Configuracion(perfil="datos/perfil"), entorno={"RUTA": "/tmp"})
    servidor = ficha["mcpServers"]["playwright"]
    assert servidor["type"] == "stdio"
    assert servidor["command"] == "npx"
    assert servidor["args"] == argumentos(Configuracion(perfil="datos/perfil"))
    assert json.loads(json.dumps(ficha)) == ficha


def test_el_toml_lleva_las_herramientas_quitadas():
    texto = a_toml(Configuracion(), desactivadas=list(PELIGROSAS))
    assert texto.startswith("[mcp_servers.playwright]")
    assert "disabled_tools" in texto
    assert "browser_run_code_unsafe" in texto
    assert "disabled_tools" not in a_toml(Configuracion())


def test_un_perfil_y_una_sesion_a_la_vez_se_avisan():
    avisos = revisar(Configuracion(perfil="datos/perfil", sesion="datos/s.json"))
    assert any("--isolated y --user-data-dir" in aviso for aviso in avisos)
    assert any("--isolated y --storage-state" in aviso for aviso in avisos)
    assert any("una instancia a la vez" in aviso for aviso in avisos)


def test_sin_origenes_y_sin_caps_se_avisan():
    avisos = revisar(Configuracion(sesion="datos/s.json"))
    assert any("--allowed-origins" in aviso for aviso in avisos)
    assert any("--caps=storage" in aviso for aviso in avisos)


def test_la_herramienta_peligrosa_se_avisa_solo_si_sigue_activa():
    nombres = ["browser_navigate", *PELIGROSAS]
    activas = revisar(Configuracion(origenes=["http://127.0.0.1:8931"]), nombres)
    avisadas = revisar(
        Configuracion(origenes=["http://127.0.0.1:8931"], desactivadas=list(PELIGROSAS)),
        nombres,
    )
    assert any("browser_run_code_unsafe" in aviso for aviso in activas)
    assert not any("browser_run_code_unsafe" in aviso for aviso in avisadas)


def test_una_configuracion_cuidada_no_trae_avisos():
    config = Configuracion(
        viewport="1280x720",
        origenes=["http://127.0.0.1:8931"],
        desactivadas=list(PELIGROSAS),
    )
    assert revisar(config) == []
import json
import os
import shutil
import statistics
import subprocess
import time
from pathlib import Path

PORTAL = "http://127.0.0.1:8933"
TAREA = (
    f"Entra en {PORTAL}/entrar con el usuario brujula y la clave prueba-brujula y pide "
    "una recogida para el lunes 5 de enero de 2026: dos bultos en Camino del Refugio 17, "
    "Jaca. Cuando termines, copia el texto con el que la página la confirma."
)
VIAS = {"Servidor MCP": ("con-mcp", TAREA),
        "CLI con skill": ("con-cli", "$playwright-cli " + TAREA)}
PRECIO = {"entrada": 0.10, "cache": 0.01, "escritura": 0.125, "salida": 0.50}  # $ / millón
SESIONES = Path(os.environ.get("CODEX_HOME", Path.home() / ".codex")) / "sessions"
REGISTRO = Path("recogidas.jsonl")
VECES = 3


def es(numero, decimales=0):
    """El número con punto de millar y coma decimal."""
    return f"{numero:,.{decimales}f}".translate(str.maketrans(",.", ".,"))


def recogidas():
    return REGISTRO.read_text(encoding="utf-8").splitlines() if REGISTRO.exists() else []


def lanzar(carpeta, peticion):
    antes, inicio = len(recogidas()), time.monotonic()
    orden = [shutil.which("codex"), "exec", "--trust", "--json", "-C", carpeta, peticion]
    r = subprocess.run(orden, stdin=subprocess.DEVNULL, capture_output=True,
                       encoding="utf-8")
    segundos = time.monotonic() - inicio
    Path(f"{carpeta}.jsonl").write_text(r.stdout, encoding="utf-8")
    eventos = [json.loads(x) for x in r.stdout.splitlines() if x.startswith("{")]
    uso = next(e for e in eventos if e["type"] == "turn.completed")["usage"]
    sesion = next(SESIONES.glob(f"*/*/*/rollout-*{eventos[0]['thread_id']}.jsonl"))
    lineas = sesion.read_text(encoding="utf-8").splitlines()
    pasos = [json.loads(x)["payload"] for x in lineas]
    pedidas = [p["info"]["last_token_usage"] for p in pasos
               if p.get("type") == "token_count" and p.get("info")]
    cache, escrito = uso["cached_input_tokens"], uso.get("cache_write_input_tokens", 0)
    coste = ((uso["input_tokens"] - cache - escrito) * PRECIO["entrada"]
             + cache * PRECIO["cache"] + escrito * PRECIO["escritura"]
             + uso["output_tokens"] * PRECIO["salida"]) / 1e6
    nuevas = recogidas()[antes:]
    bien = len(nuevas) == 1 and json.loads(nuevas[0])["fecha"] == "2026-01-05"
    return {"s": segundos, "llamadas": len(pedidas), "entrada": uso["input_tokens"],
            "contexto": pedidas[-1]["input_tokens"], "coste": coste, "bien": bien}


for via, (carpeta, peticion) in VIAS.items():
    pruebas = []
    for _ in range(VECES):
        pruebas.append(lanzar(carpeta, peticion))
        cerrar = [shutil.which("playwright-cli"), "close"]
        subprocess.run(cerrar, cwd=carpeta, capture_output=True)
    m = {k: statistics.median(p[k] for p in pruebas) for k in pruebas[0]}
    print(f"{via}: {sum(p['bien'] for p in pruebas)} de {VECES} recogidas correctas")
    print(f"  {m['s']:.0f} s, {m['llamadas']:.0f} llamadas al modelo")
    print(f"  {es(m['entrada'])} tokens de entrada en total")
    print(f"  {es(m['contexto'])} tokens de contexto en la última llamada")
    print(f"  {es(m['coste'] * 100, 2)} centavos de dólar")

import json
import shutil
import subprocess
from concurrent.futures import ThreadPoolExecutor

PORTAL = "http://127.0.0.1:8933"
TAREAS = {
    "A": f"Abre {PORTAL}/entrar y entra: usuario brujula, clave prueba-brujula.",
    "B": f"Abre {PORTAL}/panel sin iniciar sesión.",
}


def lanzar(tarea):
    orden = [shutil.which("codex"), "exec", "--trust", "--ephemeral", "--json",
             tarea + " Después lista las cookies del navegador."]
    return subprocess.run(orden, stdin=subprocess.DEVNULL, capture_output=True,
                          encoding="utf-8", check=True).stdout


def resumir(salida):
    """Título de la última página y cookies, tal como los devolvió el navegador."""
    titulo = cookies = "sin respuesta"
    for linea in salida.splitlines():
        item = json.loads(linea).get("item", {})
        if item.get("type") != "mcp_tool_call" or not item.get("result"):
            continue
        texto = item["result"]["content"][0]["text"]
        if "Page Title: " in texto:
            titulo = texto.split("Page Title: ")[1].splitlines()[0]
        if item["tool"] == "browser_cookie_list":
            cookies = ", ".join(texto.split("\n### Ran")[0].splitlines()[1:])
    return titulo, cookies


with ThreadPoolExecutor() as a_la_vez:
    salidas = list(a_la_vez.map(lanzar, TAREAS.values()))

for nombre, salida in zip(TAREAS, salidas):
    titulo, cookies = resumir(salida)
    print(f"Agente {nombre}: {titulo}")
    print(f"  cookies: {cookies}")

import json
import time
from pathlib import Path
from urllib.parse import urlsplit

from playwright.sync_api import Error, sync_playwright

POLITICA = json.loads(Path("politica.json").read_text())
if Path(".puerto").is_file():
    puerto = Path(".puerto").read_text(encoding="utf-8").strip()
    POLITICA["direcciones"] = [
        f"http://127.0.0.1:{puerto}" if direccion == "http://127.0.0.1:8931" else direccion
        for direccion in POLITICA["direcciones"]
    ]
PORTAL = POLITICA["direcciones"][0]


def filtrar(ruta):
    partes = urlsplit(ruta.request.url)
    if f"{partes.scheme}://{partes.netloc}" in POLITICA["direcciones"]:
        return ruta.continue_()
    return ruta.abort()


def abrir(navegador):
    contexto = navegador.new_context(accept_downloads=POLITICA["descargas"])
    contexto.route("**/*", filtrar)
    pagina = contexto.new_page()
    pagina.set_default_timeout(5000)
    return pagina


def pagina_externa(pagina):
    try:
        puerto = Path(".puerto-fuera").read_text(encoding="utf-8").strip()
        pagina.goto(f"http://127.0.0.1:{puerto}/")
        return "SE HA ABIERTO"
    except Error as error:
        return "bloqueada, " + error.message.split(" at ")[0]


def descarga(pagina):
    pagina.goto(f"{PORTAL}/envios/BR-24077", wait_until="domcontentloaded")
    enlace = pagina.get_by_role("link", name="Descargar albarán")
    enlace.wait_for(state="visible")
    try:
        with pagina.expect_download() as espera:
            enlace.click()
        espera.value.save_as("albaran.svg")
        return "SE HA GUARDADO"
    except Error:
        return "rechazada, no hay fichero"


def recogida(pagina):
    if "solicitar_recogida" not in POLITICA["acciones"]:
        return "denegada, no está en la política"
    pagina.goto(f"{PORTAL}/entrar")
    pagina.get_by_label("Usuario").fill("brujula")
    pagina.get_by_label("Contraseña").fill("prueba-brujula")
    pagina.get_by_role("button", name="Entrar").click()
    pagina.goto(f"{PORTAL}/recogidas/nueva")
    pagina.get_by_label("Fecha de recogida (dd/mm/aaaa)").fill("05/01/2026")
    pagina.get_by_label("Dirección de recogida").fill("Avenida de Goya 23, Zaragoza")
    pagina.get_by_role("button", name="Solicitar recogida").click()
    return "SE HA PEDIDO"


def sesion(pagina):
    pagina.goto(f"{PORTAL}/panel")
    heredada = pagina.url.endswith("/panel")
    return "ENTRA sin clave" if heredada else "pide entrar, no hereda nada"


def ejecucion_eterna(pagina, pausa):
    inicio = time.monotonic()
    for paso in range(1, 1000):
        if paso > POLITICA["pasos"]:
            return f"parada tras {paso - 1} pasos, por el máximo de pasos"
        if time.monotonic() - inicio > POLITICA["segundos"]:
            return f"parada tras {paso - 1} pasos, por el máximo de tiempo"
        time.sleep(pausa)


INTENTOS = [
    ("direcciones", "abrir una web ajena", pagina_externa),
    ("acciones", "pedir una recogida", recogida),
    ("descargas", "bajar el albarán", descarga),
    ("sesion", "abrir el panel sin entrar", sesion),
    ("pasos", "un agente que no para", lambda p: ejecucion_eterna(p, 0)),
    ("segundos", "un agente lento", lambda p: ejecucion_eterna(p, 2)),
]

if __name__ == "__main__":
    with sync_playwright() as p, open("intentos.jsonl", "w") as informe:
        navegador = p.chromium.launch()
        for regla, intento, probar in INTENTOS:
            pagina = abrir(navegador)
            resultado = probar(pagina)
            pagina.context.close()
            fila = {"regla": regla, "intento": intento, "resultado": resultado}
            informe.write(json.dumps(fila, ensure_ascii=False) + "\n")
            print(f"{regla:12} {intento:26} {resultado}")
        navegador.close()

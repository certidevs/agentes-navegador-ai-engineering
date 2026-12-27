import asyncio
import json
import os
from pathlib import Path

os.environ["ANONYMIZED_TELEMETRY"] = "false"
from browser_use import Agent, Browser, ChatOpenAI

PUERTO = Path(".puerto").read_text(encoding="utf-8").strip()
BASE = f"http://127.0.0.1:{PUERTO}"
REGISTRO = Path("recogidas.jsonl")
SALIDA = Path("metricas.jsonl")
CAMBIO = (
    "Antes de enviar, comprueba que la fecha del formulario es 05/01/2026."
)


def total_registros():
    if not REGISTRO.exists():
        return 0
    return len(REGISTRO.read_text(encoding="utf-8").splitlines())


def leer_registros():
    if not REGISTRO.exists():
        return []
    return [
        json.loads(linea)
        for linea in REGISTRO.read_text(encoding="utf-8").splitlines()
    ]


async def ejecutar(variante, numero):
    desplazamiento = 20 if variante == "revisar_fecha" else 0
    direccion = f"Almacén de prueba {numero + desplazamiento:02d}, Jaca"
    tarea = (
        f"Entra en {BASE}/entrar con brujula y prueba-brujula. Acepta las "
        f"cookies y abre {BASE}/recogidas/nueva. Solicita una recogida para "
        f"05/01/2026, con 2 bultos, en {direccion}. Cuando veas el número "
        "de recogida, dímelo."
    )
    if variante == "revisar_fecha":
        tarea += " " + CAMBIO
    antes = total_registros()
    agente = Agent(
        task=tarea,
        llm=ChatOpenAI(model="gpt-6-luna"),
        browser=Browser(
            "chromium", headless=True, allowed_domains=["127.0.0.1"]
        ),
        judge=False,
    )
    historial = await agente.run(max_steps=12)
    despues = total_registros()
    guardado = leer_registros()
    registro = guardado[-1] if guardado else {}
    linea = {
        "variante": variante,
        "ejecucion": numero,
        "pasos": int(historial.steps),
        "segundos": round(float(historial.duration_s), 2),
        "coste_usd": (
            round(float(historial.cost_usd), 8)
            if historial.cost_usd is not None
            else None
        ),
        "registros_nuevos": despues - antes,
        "verificado": (
            despues - antes == 1
            and registro.get("fecha") == "2026-01-05"
            and registro.get("bultos") == 2
            and registro.get("direccion") == direccion
        ),
    }
    with SALIDA.open("a", encoding="utf-8") as fichero:
        fichero.write(json.dumps(linea, ensure_ascii=False) + "\n")


async def main():
    SALIDA.unlink(missing_ok=True)
    for variante in ("base", "revisar_fecha"):
        for numero in range(1, 21):
            await ejecutar(variante, numero)
    mediciones = [
        json.loads(linea)
        for linea in SALIDA.read_text(encoding="utf-8").splitlines()
    ]
    for variante in ("base", "revisar_fecha"):
        grupo = [fila for fila in mediciones if fila["variante"] == variante]
        aciertos = sum(fila["verificado"] for fila in grupo)
        muestra = grupo[0]
        servidor = "OK" if muestra["verificado"] else "sin registro"
        coste = (
            f"${muestra['coste_usd']:.6f}"
            if muestra["coste_usd"] is not None
            else "sin dato"
        )
        print(
            f"{variante}: {aciertos}/20 | ejemplo: {muestra['pasos']} pasos, "
            f"{muestra['segundos']:.2f}s, {coste}, servidor={servidor}"
        )
    print(f"Registros de medición: {SALIDA}")
    print(f"Recogidas confirmadas por el servidor: {total_registros()}")


asyncio.run(main())

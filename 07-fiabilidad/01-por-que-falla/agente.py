import asyncio
import json
import os
from pathlib import Path

os.environ["ANONYMIZED_TELEMETRY"] = "false"
os.environ["BROWSER_USE_LOGGING_LEVEL"] = "warning"

from browser_use import Agent, Browser, ChatOpenAI

PUERTO = Path(".puerto").read_text(encoding="utf-8").strip()
BASE = f"http://127.0.0.1:{PUERTO}"
ARCHIVO = Path("recogidas.jsonl")
MEDICIONES = Path("ejecuciones.jsonl")


def contar_registros():
    if not ARCHIVO.exists():
        return 0
    return len(ARCHIVO.read_text(encoding="utf-8").splitlines())


def ultimo_registro():
    if not ARCHIVO.exists():
        return None
    lineas = ARCHIVO.read_text(encoding="utf-8").splitlines()
    return json.loads(lineas[-1]) if lineas else None


async def main():
    MEDICIONES.unlink(missing_ok=True)
    for numero in range(1, 21):
        anterior = contar_registros()
        tarea = (
            f"Entra en {BASE}/entrar con brujula y prueba-brujula. Acepta "
            f"las cookies. Abre {BASE}/recogidas/nueva?v=2 y solicita una "
            "recogida para el 05/01/2026 (dd/mm/aaaa), con 2 bultos, en "
            "Calle Mayor 12, Jaca. Comprueba el mensaje y dime el número."
        )
        agente = Agent(
            task=tarea,
            llm=ChatOpenAI(model="gpt-6-luna"),
            browser=Browser(
                "chromium", headless=True, allowed_domains=["127.0.0.1"]
            ),
            judge=False,
        )
        historial = await agente.run(max_steps=15)
        nuevas = contar_registros() - anterior
        registro = ultimo_registro()
        verificado = (
            nuevas == 1
            and registro is not None
            and registro["fecha"] == "2026-01-05"
            and registro["bultos"] == 2
            and registro["direccion"] == "Calle Mayor 12, Jaca"
        )
        medicion = {
            "intento": numero,
            "estado": str(historial.status),
            "pasos": int(historial.steps),
            "segundos": round(float(historial.duration_s), 2),
            "coste_usd": (
                round(float(historial.cost_usd), 8)
                if historial.cost_usd is not None
                else None
            ),
            "registros_nuevos": nuevas,
            "verificado": verificado,
        }
        with MEDICIONES.open("a", encoding="utf-8") as fichero:
            fichero.write(json.dumps(medicion, ensure_ascii=False) + "\n")
        print(
            f"intento {numero:02d}: pasos={medicion['pasos']}, "
            f"segundos={medicion['segundos']}, nuevos={nuevas}"
        )
    verificados = sum(
        json.loads(linea)["verificado"]
        for linea in MEDICIONES.read_text(encoding="utf-8").splitlines()
    )
    print(f"Ejecuciones verificadas: {verificados}/20")
    print(f"Recogidas nuevas en el servidor: {contar_registros()}")


asyncio.run(main())

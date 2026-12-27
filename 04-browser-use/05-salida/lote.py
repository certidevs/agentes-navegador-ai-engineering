import asyncio
import json
import logging
import os
from datetime import date
from pathlib import Path

from browser_use import Agent, Browser
from pydantic import BaseModel
from pydantic_ai import ModelMessagesTypeAdapter

logging.getLogger("browser_use").setLevel(logging.ERROR)
PAGINA = "http://127.0.0.1:8931"
REGISTRO = Path("recogidas.jsonl")
FECHAS = ["05/01/2026"] * 10
FECHAS[6] = "31/02/2026"


class Recogida(BaseModel):
    referencia: str
    fecha: date
    texto_leido: str


def en_el_servidor(direccion):
    lineas = REGISTRO.read_text().splitlines() if REGISTRO.exists() else []
    for fila in map(json.loads, lineas):
        if fila["direccion"] == direccion:
            return fila


async def pedir(numero, fecha, esquema=Recogida):
    direccion = f"Av. Monte {numero}"
    tarea = f"""Entra en {PAGINA}/entrar con <usuario> y <clave>.
Pide una recogida de 1 bulto en {direccion} para el {fecha}.
Devuelve la referencia y la fecha de la recogida y el texto del aviso de estado."""
    navegador = Browser("chromium", headless=True, allowed_domains=["127.0.0.1:8931"])
    claves = {PAGINA: {"usuario": "brujula", "clave": "prueba-brujula"}}
    agente = Agent(tarea, llm=os.environ["MODELO"], browser=navegador,
        sensitive_data=claves, output_model_schema=esquema, judge=True)
    r = await agente.run(max_steps=20, timeout=180)
    Path("ejecuciones").mkdir(exist_ok=True)
    mensajes = ModelMessagesTypeAdapter.dump_json(r.messages)
    Path(f"ejecuciones/{numero}.json").write_bytes(mensajes)
    return r, en_el_servidor(direccion)


async def main():
    print("n  estado    agente juez  pasos referencia  fecha      servidor  ok   seg  usd")
    iguales, segundos, coste = 0, 0, 0
    for numero, fecha in enumerate(FECHAS, 1):
        r, fila = await pedir(numero, fecha)
        s = r.structured_output
        juez = r.judgement.success if r.judgement else None
        ref, dia = (s.referencia, str(s.fecha)) if s else ("-", "-")
        igual = bool(s and fila) and (ref, dia) == (fila["numero"], fila["fecha"])
        iguales, segundos = iguales + igual, segundos + r.duration_s
        coste += r.cost_usd
        print(f"{numero:<2} {r.status:<9} {r.success!s:<6} {juez!s:<5} {r.steps:<5} "
              f"{ref[:11]:<11} {dia:<10} {(fila or {}).get('numero', '-'):<9} "
              f"{'si' if igual else 'NO':<3} {r.duration_s:>4.0f} {r.cost_usd:.4f}")
    print(f"coinciden con el servidor: {iguales} de 10")
    print(f"segundos: {segundos:.0f}   coste: {coste:.4f} dólares")


if __name__ == "__main__":
    asyncio.run(main())

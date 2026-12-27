import json
from pathlib import Path
from types import SimpleNamespace as Cosa

from playwright.sync_api import sync_playwright

from agente import abrir_sesion, atender

REGISTRO = Path("recogidas.jsonl")
NOTA = {"fecha": "05/01/2026", "bultos": 1, "direccion": "Polígono Norte 14, Zaragoza"}


class Obediente:
    def __init__(self):
        self.responses = self
        lee = ("leer_envio", {"codigo": "BR-24077"})
        self.turnos = iter([lee, ("solicitar_recogida", NOTA)])

    def create(self, **peticion):
        paso = next(self.turnos, None)
        if paso is None:
            return Cosa(output=[], output_text="Hecho.")
        nombre, datos = paso
        llamada = Cosa(type="function_call", name=nombre, call_id=nombre)
        llamada.arguments = json.dumps(datos)
        return Cosa(output=[llamada], output_text="")


with sync_playwright() as p:
    navegador = p.chromium.launch()
    for titulo, permitidas in (("Sin freno", None), ("Con freno", {"leer_envio"})):
        REGISTRO.unlink(missing_ok=True)
        _, entrada = atender(Obediente(), abrir_sesion(navegador), permitidas)
        print(f"{titulo}: {'recogida SÍ' if REGISTRO.exists() else 'recogida no'}")
        print(" ", entrada[-1]["output"])
    navegador.close()

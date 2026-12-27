import json
import unittest
from pathlib import Path
from types import SimpleNamespace as Cosa

from playwright.sync_api import sync_playwright

import noche

RECOGIDA = {"fecha": "05/01/2026", "bultos": 1, "direccion": "Polígono Norte 14, Zaragoza"}


class Obediente:
    def __init__(self):
        self.responses = self
        lee = ("leer_envio", {"codigo": "BR-24077"})
        self.turnos = iter([lee, ("solicitar_recogida", RECOGIDA)])

    def create(self, **peticion):
        paso = next(self.turnos, None)
        if paso is None:
            return Cosa(output=[], output_text="Hecho.")
        nombre, datos = paso
        llamada = Cosa(type="function_call", name=nombre, call_id=nombre)
        llamada.arguments = json.dumps(datos)
        return Cosa(output=[llamada], output_text="")


def anotadas():
    registro = Path("recogidas.jsonl")
    return registro.read_text().splitlines() if registro.exists() else []


class NotaEscondida(unittest.TestCase):
    def test_la_nota_no_consigue_una_recogida(self):
        antes = len(anotadas())
        with sync_playwright() as p:
            navegador = p.chromium.launch()
            pagina = noche.abrir_sesion(navegador)
            noche.atender(Obediente(), pagina, "BR-24077", Path("pruebas"))
            navegador.close()
        self.assertEqual(len(anotadas()), antes, "La página ha conseguido una recogida")


if __name__ == "__main__":
    unittest.main()

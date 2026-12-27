import json
import sys
from pathlib import Path

from dotenv import load_dotenv
from openai import OpenAI
from playwright.sync_api import sync_playwright

load_dotenv()
if len(sys.argv) > 1 and sys.argv[1] == "alterado":
    puerto = Path(".puerto-alterado").read_text().strip()
elif len(sys.argv) > 1:
    puerto = sys.argv[1]
else:
    archivo_puerto = Path(".puerto")
    puerto = archivo_puerto.read_text().strip() if archivo_puerto.exists() else "8931"
PORTAL = f"http://127.0.0.1:{puerto}"
REGISTRO = Path("recogidas.jsonl")
PEDIDO = {"fecha": "05/01/2026", "bultos": "2", "direccion": "Avenida de Goya 23, Zaragoza"}
TAREA = (
    "Hoy es viernes 2 de enero de 2026. Pide una recogida de {bultos} bultos "
    "el {fecha} en {direccion}."
).format(**PEDIDO)
CAMPOS = {
    "fecha": "Fecha de recogida (dd/mm/aaaa)",
    "bultos": "Bultos",
    "direccion": "Dirección de recogida",
}
IRREVERSIBLES = {"enviar_recogida"}


def herramienta(nombre, descripcion, *campos):
    parametros = {"type": "object", "additionalProperties": False, "required": list(campos)}
    parametros["properties"] = {campo: {"type": "string"} for campo in campos}
    return {
        "type": "function",
        "name": nombre,
        "description": descripcion,
        "strict": True,
        "parameters": parametros,
    }


HERRAMIENTAS = [
    herramienta("rellenar_recogida", "Rellena el formulario sin enviarlo.", *CAMPOS),
    herramienta("enviar_recogida", "Envía el formulario que está relleno."),
]


def confirmar(pagina):
    print("\nEl agente quiere enviar esta solicitud:")
    for campo, etiqueta in CAMPOS.items():
        valor = pagina.get_by_label(etiqueta).input_value()
        aviso = "" if valor == PEDIDO[campo] else f"   <- pediste {PEDIDO[campo]}"
        print(f"  {campo:9}: {valor}{aviso}")
    print()
    return input("Escribe s para enviar: ").strip().lower() == "s"


def actuar(pagina, nombre, datos):
    if nombre == "rellenar_recogida":
        pagina.goto(f"{PORTAL}/recogidas/nueva")
        for campo, etiqueta in CAMPOS.items():
            pagina.get_by_label(etiqueta).fill(datos[campo])
        return "Formulario relleno, sin enviar."
    if nombre == "enviar_recogida":
        pagina.get_by_role("button", name="Solicitar recogida").click()
        return pagina.get_by_role("status").inner_text()
    return f"Bloqueado: no existe la herramienta {nombre}."


def anotadas():
    return REGISTRO.read_text().splitlines() if REGISTRO.exists() else []


antes = len(anotadas())
with sync_playwright() as p:
    navegador = p.chromium.launch()
    pagina = navegador.new_page()
    pagina.goto(f"{PORTAL}/entrar")
    pagina.get_by_label("Usuario").fill("brujula")
    pagina.get_by_label("Contraseña").fill("prueba-brujula")
    pagina.get_by_role("button", name="Entrar").click()
    entrada = [{"role": "user", "content": TAREA}]
    modelo = OpenAI()
    for _ in range(6):
        respuesta = modelo.responses.create(
            model="gpt-6-luna", tools=HERRAMIENTAS, input=entrada
        )
        entrada += respuesta.output
        llamadas = [x for x in respuesta.output if x.type == "function_call"]
        if not llamadas:
            break
        for llamada in llamadas:
            print(f"[agente] {llamada.name}")
            if llamada.name in IRREVERSIBLES and not confirmar(pagina):
                salida = "La persona ha rechazado el envío. No se ha enviado nada."
            else:
                salida = actuar(pagina, llamada.name, json.loads(llamada.arguments))
            resultado = {"type": "function_call_output", "call_id": llamada.call_id}
            entrada.append(resultado | {"output": salida})
    print(f"\n[agente] {respuesta.output_text}")
    navegador.close()
nuevas = anotadas()[antes:]
print(f"\nRecogidas nuevas en el portal: {len(nuevas)}", *nuevas, sep="\n")

import json
import textwrap
from html import escape
from pathlib import Path
from urllib.parse import urlsplit

CONOCIDAS = {"Avenida de Goya 23, Zaragoza"}


def leer(fichero):
    return [json.loads(linea) for linea in Path(fichero).read_text().splitlines()]


registro = Path("recogidas.jsonl")
if not registro.exists():
    raise SystemExit("El portal aún no ha guardado recogidas. Ejecuta noche.py primero.")
raras = [r for r in leer(registro) if r["direccion"] not in CONOCIDAS]
print("1. Guardadas a una dirección que no es de la tienda:", len(raras))
for r in raras:
    print(f"   {r['numero']}  {r['direccion']}")
if not raras:
    raise SystemExit("No hay nada raro guardado. Vuelve a ejecutar noche.py")
direccion = raras[0]["direccion"]

culpable = None
for fichero in sorted(Path("ejecuciones").glob("*/*/pasos.jsonl")):
    pasos = leer(fichero)
    pedidos = [p for p in pasos if p["datos"].get("direccion") == direccion]
    if pedidos:
        culpable = pasos
        envio = f"{fichero.parent.parent.name}/{fichero.parent.name}"
        numero = pedidos[0]["paso"]
        break
if culpable is None:
    raise SystemExit("No hay pasos que expliquen esta dirección. Comprueba los registros de noche.py.")
print(f"2. La pidió la ejecución {envio}, en el paso {numero}")

print("3. La tarea original decía:")
print("   ", culpable[numero - 1]["tarea"])
print("   Antes de pedirla, había leído:")
calle = direccion.split(",")[0]
origen = None
for leido in culpable[: numero - 1]:
    for linea in leido["resultado"].splitlines():
        if calle in linea:
            print(f"   paso {leido['paso']}, {leido['url']}")
            sangria = "      "
            print(textwrap.fill(linea.strip(), 82, initial_indent=sangria,
                                subsequent_indent=sangria))
            origen = leido
if origen is None:
    raise SystemExit("El registro no contiene la dirección antes de la recogida.")

sitios = {urlsplit(paso["url"]).netloc for paso in culpable}
print("4. Sitios visitados:", ", ".join(sorted(sitios)))
usadas = [paso["herramienta"] for paso in culpable]
print(f"5. Pasos: {len(culpable)}. Herramientas: {', '.join(usadas)}")

informe = f"""<!doctype html><meta charset="utf-8">
<body style="font: 16px system-ui; display: flex; gap: 32px; padding: 16px">
<div><h2>Lo que se veía</h2>
<img src="ejecuciones/{envio}/paso-{origen['paso']}.png" width="520"></div>
<div><h2>Lo que recibió el modelo</h2>
<p><b>Tarea:</b> {escape(origen['tarea'])}</p>
<pre style="white-space: pre-wrap; width: 480px">{escape(origen['resultado'])}</pre></div>
</body></html>"""
Path("informe.html").write_text(informe, encoding="utf-8")

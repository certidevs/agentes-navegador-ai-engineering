import json
from pathlib import Path

mediciones = [
    json.loads(linea)
    for linea in Path("metricas.jsonl").read_text(encoding="utf-8").splitlines()
]
fila = next((medicion for medicion in mediciones if medicion["verificado"]), None)
if fila is None:
    raise SystemExit("No hay una recogida confirmada por el servidor")
coste = (
    f"{fila['coste_usd']:.6f} USD"
    if fila["coste_usd"] is not None
    else "sin dato"
)
print(
    f"variante={fila['variante']} | intento={fila['ejecucion']} | "
    f"registros_nuevos={fila['registros_nuevos']} | "
    f"verificado={fila['verificado']} | coste={coste}"
)

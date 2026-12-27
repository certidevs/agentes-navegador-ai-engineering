import json
from pathlib import Path

registros = [
    json.loads(linea)
    for linea in Path("recogidas.jsonl").read_text(encoding="utf-8").splitlines()
]
esperadas = {
    f"Almacén de prueba {numero:02d}, Jaca"
    for numero in range(1, 21)
}
encontradas = {registro["direccion"] for registro in registros}
assert encontradas == esperadas
assert len(registros) == 20
assert all(
    registro["fecha"] == "2026-01-05" and registro["bultos"] == 2
    for registro in registros
)
print(f"Registros del servidor: {len(registros)}")
print(f"Direcciones únicas verificadas: {len(encontradas)}")
print(f"Fechas y bultos correctos: {len(registros)}")

import subprocess
import sys

for fichero, retorno_esperado in (
    ("test_mutante.py", 1),
    ("test_recogida.py", 0),
):
    resultado = subprocess.run(
        [sys.executable, "-m", "pytest", "-q", fichero],
        capture_output=True,
        text=True,
        check=False,
    )
    salida = resultado.stdout + resultado.stderr
    resumen = next(
        linea
        for linea in reversed(salida.splitlines())
        if " passed" in linea or " failed" in linea or " error" in linea
    )
    print(f"{fichero}: {resumen}")
    if resultado.returncode != retorno_esperado:
        raise SystemExit(f"Resultado inesperado al ejecutar {fichero}")
    if retorno_esperado:
        motivo = next(
            linea.strip()
            for linea in salida.splitlines()
            if "TimeoutError:" in linea
        )
        print(f"Fallo esperado: {motivo.split('TimeoutError:', 1)[1].strip()}")

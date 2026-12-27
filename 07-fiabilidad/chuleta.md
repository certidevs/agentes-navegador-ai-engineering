# Chuleta del módulo 7: fiabilidad

La sintaxis que aparece en las lecciones, en tabla. La explicación está en la
lección del curso.

## Esperar por estado, no por tiempo

| Código | Qué hace |
|---|---|
| `pagina.wait_for_timeout(2000)` | Duerme un rato fijo: se rompe si la API tarda |
| `expect(estado).to_contain_text("En reparto", timeout=6000)` | Espera a que el texto aparezca |
| `pagina.wait_for_url(f"{BASE}/panel*")` | Espera al cambio de página |
| `pagina.get_by_role("status")` | El sitio donde la página escribe el resultado |
| `pagina.route("**/api/envios/BR-24077", lenta)` | Retarda una llamada para probarla |
| `pagina.add_init_script("...")` | Retarda `fetch` antes de que cargue la página |

## Escribir una prueba que se queda en pie

| Localizador | Cuándo se rompe |
|---|---|
| `get_by_role("button", name="Pedir recogida")` | Solo si cambia el nombre del botón |
| `get_by_label("Bultos")` | Solo si cambia la etiqueta |
| `locator("main > form > button:nth-child(4)")` | En cuanto el botón cambia de sitio |
| `expect(...).to_have_text(re.compile(...))` | Cuando el texto cambia de forma, no de fondo |

## Ejecutar muchas veces

| Orden o código | Qué hace |
|---|---|
| `@pytest.mark.parametrize("numero", range(1, 21))` | Veinte ejecuciones de la misma prueba |
| `uv run pytest -n 4 -q` | En cuatro procesos a la vez |
| `navegador.new_context()` por caso | Sesión aislada en cada ejecución |
| `pagina.set_default_timeout(1000)` | Falla antes y con un mensaje claro |
| `contexto.tracing.start(screenshots=True, snapshots=True)` | Guarda la traza del caso |
| `contexto.tracing.stop(path="trazas/fallo.zip")` | Solo la del caso que falló |

## Guardar y consultar mediciones

| Código | Qué hace |
|---|---|
| `{"variante": ..., "verificado": ..., "segundos": ...}` | Una medición, una línea |
| `json.dumps(linea) + "\n"` | La escribe en el fichero |
| `duckdb.sql("... read_json_auto('metricas.jsonl')")` | Consulta el fichero |
| `round(median(segundos), 2)` | La duración típica |
| `sum(CASE WHEN verificado THEN 1 ELSE 0 END)` | Los aciertos |
| `nullif(x, 0)` | Evade la división por cero |

## Comprobar lo que quedó guardado

| Comprobación | Por qué |
|---|---|
| Un dirección distinta por ejecución | Los datos se aíslan y no se pisan |
| `len(despues) == antes + 1` | La prueba dejó exactamente un registro |
| `registro["fecha"] == "2026-01-05"` | Lo que guardó el portal, no lo que dijo el agente |
| `encontradas == esperadas` | Ninguna ejecución se quedó por el camino |

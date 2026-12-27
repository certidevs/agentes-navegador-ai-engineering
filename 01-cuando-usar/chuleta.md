# Chuleta del módulo 1: cuándo usar un agente

La sintaxis que aparece en las lecciones, en tabla. La explicación de por qué se
usa cada cosa está en la lección del curso.

## Pedir datos a una API

| Orden | Qué hace |
|---|---|
| `urllib.request.urlopen(direccion)` | Abre una dirección y devuelve la respuesta |
| `json.load(respuesta)` | Convierte el cuerpo de la respuesta en un dict |
| `json.loads(texto)` | Lo mismo, pero desde un texto ya leído |
| `time.perf_counter()` | El reloj más fino para medir cuánto tarda un paso |
| `time.monotonic()` | El reloj para medir duraciones sin que lo muevan |
| `statistics.median(tiempos)` | La mediana, que no la mueve una llamada lenta |

## Escribir un script con Playwright

| Orden | Qué hace |
|---|---|
| `async with async_playwright() as p:` | Arranca y cierra Playwright |
| `p.chromium.launch()` | Abre un Chromium; `headless=True` para que no se vea |
| `navegador.new_page()` | Una pestaña nueva |
| `pagina.set_default_timeout(3000)` | Cuánto espera antes de rendirse en cada paso |
| `await pagina.goto(url)` | Abre una dirección |
| `pagina.get_by_label("Usuario")` | Un campo buscado por el texto de su etiqueta |
| `pagina.get_by_role("button", name="Entrar")` | Un elemento por su rol y su nombre |
| `await campo.fill("texto")` | Escribe en el campo |
| `await boton.click()` | Pulsa el elemento |
| `await pagina.get_by_role("status").text_content()` | Lee lo que anuncia la página |
| `await navegador.close()` | Cierra el navegador |

## Escribir un agente con Browser Use

| Orden | Qué hace |
|---|---|
| `Agent(task=..., llm=..., browser=...)` | Un agente con su tarea, su modelo y su navegador |
| `Browser("chromium", headless=True, allowed_domains=[...])` | El navegador local, acotado a esos orígenes |
| `ChatOpenAI(model=...)` | El modelo que decide cada paso |
| `await agente.run(max_steps=10)` | Ejecuta la tarea y limita los pasos |
| `historial.final_result()` | Lo que el agente responde al final |
| `historial.total_duration_seconds()` | Cuánto ha tardado |
| `historial.number_of_steps()` | Cuántos pasos ha dado |
| `historial.usage` | Los tokens de cada llamada, con su caché |
| `Browser(keep_alive=True)` / `await navegador.stop()` | Reutilizar el navegador y cerrarlo al final |
| `os.environ["ANONYMIZED_TELEMETRY"] = "false"` | Se pone antes de importar la biblioteca |

## Medir el coste de un modelo

| Orden | Qué hace |
|---|---|
| `cliente.responses.create(model=..., input=...)` | Una llamada al modelo |
| `respuesta.output_text` | La respuesta, en texto |
| `respuesta.usage.input_tokens` | Todo lo que se envió al modelo |
| `respuesta.usage.output_tokens` | Lo que el modelo ha escrito |
| `uso["cache_read"]`, `uso.get("cache_write", 0)` | Las partes de la entrada que salen de la caché |
| `tools=[{"type": "computer"}]` | La herramienta de uso del ordenador |
| `previous_response_id=respuesta.id` | Continuar la misma conversación |
| `json.loads(linea)` de `recogidas.jsonl` | Lo que el portal guardó de verdad |

## Las cuatro opciones, en una línea cada una

| Opción | Cuándo | Qué paga |
|---|---|---|
| API | Si existe para lo que necesitas | Una petición de red |
| Script | Si la ruta es fija y se repite | Tiempo de página |
| Agente | Si la página cambia o la ruta no la conoces | Un modelo por paso |
| Uso del ordenador | Si la tarea solo existe en pantalla | Un modelo por paso, con capturas |

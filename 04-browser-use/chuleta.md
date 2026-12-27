# Chuleta del módulo 4: Browser Use

La sintaxis que aparece en las lecciones, en tabla. La explicación está en la
lección del curso.

## Arrancar el agente

| Código | Qué hace |
|---|---|
| `Agent(tarea, "openai:gpt-6-luna")` | El modelo y la tarea |
| `Browser("chromium", headless=True)` | Un Chromium local, no el de la nube |
| `allowed_domains=["127.0.0.1:8931"]` | A qué orígenes puede ir |
| `sensitive_data={url: {...}}` | Claves que la tarea menciona entre `<...>` |
| `tools=tools` | Las funciones que el modelo puede llamar |
| `output_model_schema=MiEsquema` | La salida, con tipo |
| `judge=True` | Un segundo modelo mira si hizo falta |
| `extend_system_message="..."` | Una regla que se añade al prompt |
| `agente.run_sync(max_steps=20, timeout=180)` | Ejecuta y devuelve el resultado |

## Lo que devuelve

| Atributo | Qué es |
|---|---|
| `r.status` | Cómo terminó |
| `r.success` | Si el agente cree que lo logró |
| `r.steps` | Cuántos pasos usó |
| `r.duration_s` | Segundos |
| `r.cost_usd` | Dólares |
| `r.final_result()` | Su respuesta, en texto |
| `r.structured_output` | La salida ya convertida al esquema |
| `r.judgement.success` | El veredicto del juez, si lo pediste |
| `r.messages` | El histórico completo, con las llamadas |

## Funciones que el modelo puede llamar

| Código | Qué hace |
|---|---|
| `tools = Tools()` | El grupo de herramientas |
| `@tools.action("Descripción")` | Registra la función debajo |
| `def f(cuantos: int) -> list[str]` | Los tipos se convierten en el esquema |
| `funcion.tool_def.name` | El nombre que ve el modelo |
| `funcion.tool_def.parameters_json_schema` | Sus argumentos |

## Guardar y releer una ejecución

| Código | Qué hace |
|---|---|
| `ModelMessagesTypeAdapter.dump_json(r.messages)` | El histórico a bytes |
| `ModelMessagesTypeAdapter.validate_json(bytes)` | Lo vuelve a leer |
| `parte.part_kind == "tool-call"` | Las llamadas que hizo |
| `parte.args_as_dict()` | Sus argumentos |
| `isinstance(parte.content_item, BinaryContent)` | Una captura dentro del histórico |

## Escribir la tarea

| Parte | Ejemplo |
|---|---|
| La fecha con nombre | `el lunes 5 de enero de 2026` |
| El formato del campo | `El portal pide dd/mm/aaaa` |
| La comprobación antes de enviar | `comprueba que el campo pone 05/01/2026` |
| La salida si falta un dato | `Si falta un dato, no envíes y dilo` |
| La clave por su nombre | `con <usuario> y <clave>` |

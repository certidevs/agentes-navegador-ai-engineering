# Chuleta del módulo 5: el uso del ordenador

La sintaxis que aparece en las lecciones, en tabla. La explicación está en la
lección del curso.

## Pedir una acción al modelo

| Código | Qué hace |
|---|---|
| `cliente.responses.create(model=..., tools=[{"type": "computer"}])` | Abre el bucle |
| `store=True` | Guarda la respuesta para enlazar la vuelta siguiente |
| `previous_response_id=respuesta.id` | Cuelga la vuelta de la anterior |
| `{"type": "computer_call_output", "call_id": ..., "output": ...}` | La captura de resultado |
| `"detail": "original"` | Manda la imagen sin reducirla |
| `respuesta.output` | Las salidas, con sus `computer_call` |
| `llamada.actions[0].model_dump()` | La acción, como diccionario |
| `respuesta.usage.input_tokens_details.image_tokens` | Los tokens de la imagen |
| `llamada.pending_safety_checks` | Comprobaciones que hay que revisar a mano |

## Lo que puede proponer

| Acción | Cómo se ve | Qué mirar antes de ejecutarla |
|---|---|---|
| `click` | `type`, `x`, `y`, `button`, `keys` | Que la coordenada quepa en la captura |
| `screenshot` | `type` | Que no cuente como paso |
| `navigate` | `type`, `url` | Que el destino esté en la lista |
| `keypress` | `type`, `key` | Que la tecla no esté prohibida |
| `input` | `type`, `text` | Qué se escribiría, campo por campo |

## Recortar el navegador

| Código | Qué hace |
|---|---|
| `contexto.route("**/*", limitar_red)` | Pasa cada petición por tu filtro |
| `route.continue_()` | Deja pasar la petición |
| `route.abort()` | La corta |
| `urlsplit(url).port` | El puerto de la dirección |
| `navegador.new_context(viewport={...})` | La ventana, que es lo que se fotografía |

## Comprobar el resultado

| Código | Qué hace |
|---|---|
| `pagina.locator("main").inner_text()` | El texto de la página |
| `pagina.wait_for_url(f"{PORTAL}/envios/BR-24077*")` | Espera a cambiar de página |
| `pagina.get_by_role("status").wait_for(state="visible")` | Espera al aviso de estado |
| `pagina.mouse.click(x, y)` | Ejecuta el clic en el navegador local |
| `pagina.screenshot()` | La captura, en bytes |

## Guardar la evidencia

| Código | Qué hace |
|---|---|
| `pagina.locator("main").screenshot(path=...)` | Una captura de la parte que cambia |
| `html.escape(texto)` | Escribe un título sin romper el HTML |
| `json.loads(linea)` | Lee lo que el portal guardó en su registro |

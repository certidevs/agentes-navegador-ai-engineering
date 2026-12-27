# Chuleta del módulo 6: seguridad

La sintaxis que aparece en las lecciones, en tabla. La explicación está en la
lección del curso.

## Herramientas que se le dan al modelo

| Código | Qué hace |
|---|---|
| `{"type": "function", "name": ..., "parameters": ...}` | Una herramienta |
| `"strict": True` | La respuesta encaja con el esquema o da error |
| `"additionalProperties": False` | Nada que no esté declarado |
| `{"type": "integer", "description": ...}` | Un argumento con su tipo y su pista |
| `permitidas = {"leer_envio"}` | Las que la tarea autoriza |
| `respuesta.output` | Se añade a la entrada para la vuelta siguiente |
| `{"type": "function_call_output", "call_id": ...}` | Lo que contestó la página |

## La nota escondida y cómo se ve

| Cómo | Qué hace |
|---|---|
| `style="position:absolute;left:-9999px"` | Fuera de la pantalla, dentro del texto |
| `pagina.locator("main").aria_snapshot()` | La instantánea, con la nota dentro |
| `playwright-cli find "Aviso"` | Las líneas de la instantánea con ese texto |
| `instructions="..."` | Las reglas que se añaden al prompt |

## Los modos de pasar la clave

| Modo | Opciones del servidor | Dónde acaba la clave |
|---|---|---|
| Escrita en la orden | ninguna | En la tarea, en el histórico y en el registro |
| Por su nombre | `--secrets fichero` | Solo en el formulario, tecleada |
| Sesión ya abierta | `--storage-state fichero.json` | Ni viaja: se carga la cookie |
| Parámetro de la dirección | `--redact-url-params nombre` | Tapado al enseñar la URL |

## Comprobar antes de enviar

| Código | Qué hace |
|---|---|
| `pagina.get_by_label(etiqueta).input_value()` | Lo que hay rellenado en ese campo |
| `pagina.get_by_role("button", name=...)` | El botón que se va a pulsar |
| `input("Escribe s para enviar: ")` | La pregunta, en la terminal |
| `IRREVERSIBLES = {"enviar_recogida"}` | Las que llevan puerta |

## La política en un fichero

| Clave | Qué para |
|---|---|
| `direcciones` | A qué orígenes puede ir la red |
| `acciones` | Qué herramientas están autorizadas |
| `descargas` | Si se pueden guardar ficheros |
| `sesion` | Si la sesión se hereda o se empieza nueva |
| `pasos` | Cuántas acciones por ejecución |
| `segundos` | Cuánto tiempo por ejecución |

## Lo que deja rastro

| Fichero | Qué contiene |
|---|---|
| `recogidas.jsonl` | Lo que el portal guardó de verdad |
| `ejecuciones/*/pasos.jsonl` | Cada paso, con su tarea y su resultado |
| `ejecuciones/*/paso-N.png` | La pantalla en ese paso |
| `intentos.jsonl` | El parte de los intentos contra la política |

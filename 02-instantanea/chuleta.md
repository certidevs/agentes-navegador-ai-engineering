# Chuleta del módulo 2: la instantánea de accesibilidad

La sintaxis que aparece en las lecciones, en tabla. La explicación está en la
lección del curso.

## La gramática de una instantánea

| Línea | Cómo se lee |
|---|---|
| `- main:` | Un grupo: abre y sus hijos van sangrados |
| `- textbox "Usuario"` | Rol y nombre accesible, entre comillas |
| `- checkbox "Seguir BR-24077" [checked]` | Con sus estados entre corchetes |
| `- button "Entrar" [ref=e11]` | La referencia vale solo en esta sesión |
| `- text: Usuario` | Un nodo de texto, no un elemento |
| `- /url: /panel` | Un dato del elemento anterior, no un elemento |
| `- spinbutton "Bultos": "1"` | El valor del control después de los dos puntos |

| Rol | De dónde sale el nombre |
|---|---|
| `button` | Su texto visible |
| `textbox` | La etiqueta asociada con `for` |
| `checkbox` | Su `aria-label` |
| `img` | Su `alt`; con `alt=""` no aparece |

## Órdenes de Playwright CLI

| Orden | Qué hace |
|---|---|
| `playwright-cli -s=alumno open url` | Abre una sesión aislada y una página |
| `playwright-cli goto url` | Cambia de página en la sesión |
| `playwright-cli snapshot --raw` | La instantánea por la terminal |
| `playwright-cli snapshot --filename=x.yml` | La guarda en un fichero |
| `playwright-cli snapshot "table"` | Solo la parte que pide ese selector |
| `playwright-cli find "texto"` | Las líneas de la instantánea que contienen ese texto |
| `playwright-cli check "selector"` | Marca una casilla |
| `playwright-cli fill "#usuario" valor` | Escribe en un campo |
| `playwright-cli click e33` | Pulsa por referencia; caduca al cambiar de página |
| `playwright-cli generate-locator e33` | Convierte la referencia en un localizador |
| `playwright-cli screenshot --filename=x.png` | La captura de la página |
| `playwright-cli close` | Cierra la sesión |

## Localizadores y accesibilidad en Playwright

| Orden | Qué hace |
|---|---|
| `pagina.get_by_role("button", name="Entrar")` | Por rol y nombre accesible |
| `pagina.get_by_label("Usuario")` | Por la etiqueta del campo |
| `pagina.get_by_role("row", name=re.compile("BR-24077"))` | La fila que contiene ese texto |
| `fila.get_by_role("button", name="Solicitar")` | Un elemento dentro de otro |
| `pagina.locator("body").aria_snapshot()` | La instantánea desde Python |
| `pagina.get_by_role("status")` | La región que anuncia el resultado |
| `pagina.get_by_role("button").count()` | Cuántos coinciden; dos es un fallo |

## Arreglos de accesibilidad

| Defecto | Arreglo |
|---|---|
| Campo sin etiqueta | `<label for="direccion">Dirección</label><input id="direccion">` |
| Botón hecho con un div | `<button>Solicitar recogida</button>` |
| Icono sin nombre | `<button aria-label="Añadir bulto">` |
| Resultado que nadie anuncia | `<p role="status">Recogida solicitada</p>` |
| Imagen que informa | Un `alt` que la describa |
| Imagen decorativa | `alt=""`, para que no aparezca en el árbol |

## Pedir la lectura a un modelo

| Forma | Cómo se envía |
|---|---|
| Instantánea | `input=f"Instantánea:\n\n{texto}"`, como texto |
| Captura | `input=[{"role": "user", "content": [{"type": "input_image", "image_url": "data:image/png;base64,..."}]}]` |
| Recorte de la página | `cli("screenshot", "--filename=mapa.png", "img[alt='Mapa']")` |
| Uso del ordenador | `tools=[{"type": "computer"}]` y `computer_call_output` con la captura |

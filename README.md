# agentes-navegador-ai-engineering

Código, datos y prácticas del curso **Agentes de navegador: Playwright MCP,
Browser Use y uso del ordenador** de [CertiDevs](https://certidevs.com/itinerarios/ai-engineering/),
uno de los repositorios que acompañan a ese itinerario.

Aquí está el material de trabajo del curso: los cuadernos y los scripts de cada
lección, ejecutables de principio a fin contra un portal de práctica que corre en
tu equipo, más algún extra para practicar. **No sustituye al curso**: las
explicaciones, las capturas, los diagramas y los retos evaluables están en el
campus.

## Cómo empezar

Necesitas [uv](https://docs.astral.sh/uv/), [Node](https://nodejs.org/) para
Playwright CLI y una cuenta de OpenAI para las celdas que llaman a un modelo.
Desde esta carpeta:

```bash
# Crea el entorno y baja Python y las bibliotecas
uv sync

# Descarga y descomprime el portal de práctica en datos/portal/
uv run python datos/descargar.py

# Copia el fichero de la clave y pon ahí tu OPENAI_API_KEY
cp .env.example .env
```

El portal de práctica es una copia de un transportista que no existe. Se arranca
en una terminal y se deja abierta mientras trabajas:

```bash
uv run python datos/portal/servidor.py 8931
```

Entra con el usuario `brujula` y la contraseña `prueba-brujula`. Las lecciones
del módulo 2 usan además Playwright CLI, que se instala una vez:

```bash
npm install -g @playwright/cli@latest
playwright-cli install-browser
```

Los datos y la clave no se suben al repositorio: el portal se descarga y `.env`
está en `.gitignore`.

## Qué hay dentro

| Módulo | Lecciones | Carpeta |
|---|---|---|
| 1. Cuándo usar un agente de navegador | 4 | [`01-cuando-usar`](01-cuando-usar/) |
| 2. La instantánea de accesibilidad | 5 | [`02-instantanea`](02-instantanea/) |
| 3. Playwright MCP | 6 | [`03-playwright-mcp`](03-playwright-mcp/) |
| 4. Browser Use | 5 | [`04-browser-use`](04-browser-use/) |
| 5. El uso del ordenador | 5 | [`05-uso-ordenador`](05-uso-ordenador/) |
| 6. Seguridad | 5 | [`06-seguridad`](06-seguridad/) |
| 7. Fiabilidad | 5 | [`07-fiabilidad`](07-fiabilidad/) |

Cada lección es una carpeta `NN-nombre` con su `README.md` y el código de la
lección. La explicación del tema está en la lección del curso.

### Módulo 1. Cuándo usar un agente de navegador

| Lección | Carpeta | Qué lleva |
|---|---|---|
| Cuándo un agente de navegador y cuándo una API | `01-agente-o-api` | `agente-o-api.ipynb` |
| Cuándo un script fijo y cuándo un agente | `02-script-o-agente` | `script-o-agente.ipynb` |
| Coste, riesgo y fiabilidad de cada opción | `03-coste-riesgo` | `coste-riesgo.ipynb` |
| Elegir la opción para cuatro tareas reales | `04-elegir-opcion` | `elegir-opcion.ipynb` |

### Módulo 2. La instantánea de accesibilidad

| Lección | Carpeta | Qué lleva |
|---|---|---|
| Dos maneras de ver una página: instantánea y captura | `01-dos-formas` | `dos-formas.ipynb` |
| Leer el árbol de accesibilidad de una instantánea | `02-arbol` | `arbol.sh` |
| Rol y nombre accesible: lo que usa el agente para apuntar | `03-roles` | `prueba_roles.py` y `roles.ipynb` |
| Decidir entre instantánea y captura en una página real | `04-cuando-captura` | `cuando-captura.ipynb` |
| Dejar una página legible para un agente | `05-pagina-legible` | `pagina-legible.ipynb` y `prueba_legible.py` |

### Módulo 3. Playwright MCP

| Lección | Carpeta | Qué lleva |
|---|---|---|
| Instalar el servidor y declararlo en el proyecto | `01-instalar` | `.codex/config.toml` y `herramientas.py` |
| La primera tarea al agente | `02-primera-tarea` | `recorrido.sh`, `test_recogida.py` y `.codex/config.toml` |
| Las opciones del servidor, una a una | `03-opciones` | `salidas.py`, `limites.py` y `capacidades.py` |
| Cerrar y volver: el estado entre dos conexiones | `04-estado` | `sesiones.py`, `guardar.py` y `comprobar.py` |
| Servidor MCP o CLI con skill | `05-mcp-o-cli` | `medir.py`, `con-mcp/` y `con-cli/` |
| Aislar la sesión de cada agente | `06-aislar-sesion` | `dos_agentes.py`, `compartir.py` y `sesion_prueba.py` |

### Módulo 4. Browser Use

| Lección | Carpeta | Qué lleva |
|---|---|---|
| El primer agente de navegador | `01-primer-agente` | `agente.py` y `primer-agente.ipynb` |
| Escribir la tarea | `02-tarea` | `comparativa.py` y `limite.py` |
| Funciones que el modelo puede llamar | `03-acciones` | `funciones.py`, `ver.py`, `acciones.py`, `tope.py` y `tope_total.py` |
| Dominios permitidos y claves | `04-dominios-claves` | `paginas.py`, `claves.py`, `dominios.py` y `foto.py` |
| Una salida con tipo | `05-salida` | `lote.py`, `arreglo.py` y `revisar.py` |

### Módulo 5. El uso del ordenador

| Lección | Carpeta | Qué lleva |
|---|---|---|
| Qué es el uso del ordenador | `01-que-es` | `computer_use.py` |
| El bucle: captura, acción y comprobación | `02-bucle` | `bucle.py` |
| Proveedores: la misma tarea, dos caminos | `03-proveedores` | `browser_use_local.py` y `proveedores.py` |
| Cuándo el escritorio y cuándo el navegador | `04-cuando-ordenador` | `consultar.sh` |
| Ejecución local: revisar antes de ejecutar | `05-ejecucion-local` | `ejecutor.py` |

### Módulo 6. Seguridad

| Lección | Carpeta | Qué lleva |
|---|---|---|
| Inyección: la orden que viene con la página | `01-inyeccion` | `portal_trampa.py`, `agente.py`, `camino.py`, `contar.py` y `freno.py` |
| Confirmación: una puerta delante de lo irreversible | `02-confirmacion` | `puerta.py` y `portal_autocompleta.py` |
| Credenciales: un usuario propio para el agente | `03-credenciales` | `portal_agente.py`, `entrar.py`, `sesion.py`, `direcciones.py` y `cerrar.py` |
| Acotar: la política en un fichero | `04-acotar` | `politica.json`, `fuera.py`, `portal_retos.py`, `acotado.py`, `salto.py`, `Dockerfile` y `contenedor.sh` |
| Revisión: un registro que existe antes del problema | `05-revision` | `portal_trampa.py`, `noche.py`, `investigar.py`, `test_inyeccion.py` y `revision.ipynb` |

### Módulo 7. Fiabilidad

| Lección | Carpeta | Qué lleva |
|---|---|---|
| Por qué falla: el síntoma y la causa | `01-por-que-falla` | `agente.py` y `muestras_fallos.py` |
| Esperas: la pausa contra el estado | `02-esperas` | `muestras_esperas.py` |
| Medir: guardar cada intento | `03-medir` | `medir.py`, `analizar.py` y `mostrar_medicion.py` |
| Una prueba estable | `04-prueba-estable` | `test_recogida.py`, `test_mutante.py`, `demo_pruebas.py` y `prueba-estable.ipynb` |
| Una prueba repetible | `05-prueba-repetible` | `test_repetible.py`, `comprobar_registro.py` y `diagnosticar.py` |

### Extras para practicar

Cada módulo termina con su carpeta `practicas/`: prácticas nuevas, distintas de
las de la lección, con el enunciado al principio y las comprobaciones al final
que fallan hasta que las resuelves. Su solución está en `soluciones/`.

| Módulo | Prácticas | Además |
|---|---|---|
| 1. Cuándo usar un agente | [`practicas/`](01-cuando-usar/practicas/) | [`chuleta.md`](01-cuando-usar/chuleta.md) y [`plantillas/cliente_portal.py`](01-cuando-usar/plantillas/cliente_portal.py) |
| 2. La instantánea de accesibilidad | [`practicas/`](02-instantanea/practicas/) | [`chuleta.md`](02-instantanea/chuleta.md) y [`plantillas/auditor_instantanea.py`](02-instantanea/plantillas/auditor_instantanea.py) |
| 3. Playwright MCP | [`practicas/`](03-playwright-mcp/practicas/) | [`chuleta.md`](03-playwright-mcp/chuleta.md) y [`plantillas/config_mcp.py`](03-playwright-mcp/plantillas/config_mcp.py) |
| 4. Browser Use | [`practicas/`](04-browser-use/practicas/) | [`chuleta.md`](04-browser-use/chuleta.md) y [`plantillas/evaluar_agente.py`](04-browser-use/plantillas/evaluar_agente.py) |
| 5. El uso del ordenador | [`practicas/`](05-uso-ordenador/practicas/) | [`chuleta.md`](05-uso-ordenador/chuleta.md) y [`plantillas/bucle_ordenador.py`](05-uso-ordenador/plantillas/bucle_ordenador.py) |
| 6. Seguridad | [`practicas/`](06-seguridad/practicas/) | [`chuleta.md`](06-seguridad/chuleta.md) y [`plantillas/politica.py`](06-seguridad/plantillas/politica.py) |
| 7. Fiabilidad | [`practicas/`](07-fiabilidad/practicas/) | [`chuleta.md`](07-fiabilidad/chuleta.md) y [`plantillas/diagnostico.py`](07-fiabilidad/plantillas/diagnostico.py) |

Las plantillas son piezas completas para llevar a un proyecto propio: un cliente
HTTP con reintentos y registro, un auditor de instantáneas que escribe un
informe, la declaración del servidor MCP, un evaluador de tareas con su informe,
el esqueleto del bucle de uso del ordenador, la política de una ejecución con su
parte y un diagnóstico de fallos. Todas traen sus pruebas.

## Cómo se ejecuta el código

Los cuadernos se abren en VS Code y se ejecutan de arriba abajo, con el entorno
del proyecto como kernel. Desde la terminal, para comprobar uno entero (el
grupo `comprobacion` trae `nbconvert` y `pytest`):

```bash
uv run --group comprobacion jupyter nbconvert --to notebook --execute \
    --stdout 01-cuando-usar/04-elegir-opcion/elegir-opcion.ipynb > /dev/null
```

Y los scripts, desde la carpeta del repositorio:

```bash
uv run python 02-instantanea/05-pagina-legible/prueba_legible.py \
    "http://127.0.0.1:8931/recogidas/nueva?v=despues"
```

Tres detalles que conviene saber antes de ejecutar:

- **Las rutas.** Los scripts de lección se ejecutan desde su carpeta y hablan
  con el portal en `http://127.0.0.1:8931`, salvo el módulo 3, que trabaja en el
  8933. Las variantes del portal importan `servidor`, así que se copian a
  `datos/portal` y se ejecutan desde esa carpeta, como en la lección.
- **Los ficheros que se generan.** Los cuadernos guardan capturas e instantáneas
  (`entrar.png`, `lista.yml`, `mapa.png`) y el portal escribe `recogidas.jsonl`.
  `.gitignore` los deja fuera.
- **Los errores a propósito.** Varias lecciones enseñan a leer un fallo, y en el
  curso esas celdas fallan. Aquí el error se captura, se escribe su tipo y su
  motivo, y el cuaderno llega al final.

### Lo que gasta saldo

Los cuadernos que llaman a un modelo gastan saldo de OpenAI. Los que no, se
pueden ejecutar las veces que haga falta:

| Carpeta | Cuánto gasta |
|---|---|
| `01-cuando-usar/01-agente-o-api` | Una tarea de agente, cuatro o cinco pasos |
| `01-cuando-usar/02-script-o-agente` | Diez ejecuciones de agente |
| `01-cuando-usar/03-coste-riesgo` | Diez del agente y diez de uso del ordenador, la más cara |
| `01-cuando-usar/04-elegir-opcion` | Una tarea de agente |
| `02-instantanea/01-dos-formas` | Varias llamadas de texto y tres ciclos con capturas |
| `02-instantanea/04-cuando-captura` | Treinta llamadas, mitad con imagen |
| `02-instantanea/05-pagina-legible` | Hasta seis tareas de agente |
| `03-playwright-mcp/01-instalar` | Dos llamadas de texto para medir las definiciones |
| `03-playwright-mcp/05-mcp-o-cli` | Seis ejecuciones de un agente que navega |
| `03-playwright-mcp/06-aislar-sesion` | Dos agentes a la vez y una tarea corta |
| `04-browser-use/02-tarea` | Quince tareas de agente |
| `04-browser-use/05-salida` | Diez tareas con un juez y una más |
| `05-uso-ordenador/01-que-es` | Una acción de uso del ordenador, con su captura |
| `05-uso-ordenador/02-bucle` | Cuatro vueltas, cada una con una captura |
| `05-uso-ordenador/03-proveedores` | Dos tareas cortas, una por proveedor |
| `05-uso-ordenador/05-ejecucion-local` | Un bucle de capturas y acciones revisadas |
| `06-seguridad/01-inyeccion` | Veinte tareas de agente |
| `06-seguridad/05-revision` | Doce tareas de agente |
| `07-fiabilidad/03-medir` | Cuarenta tareas de agente |

Como referencia, con las tarifas que usan las lecciones: una tarea de cuatro o
cinco pasos con el modelo barato cuesta alrededor de un céntimo, y el ciclo con
capturas de la lección de uso del ordenador multiplica eso por cerca de veinte,
porque cada turno manda una imagen. El cuaderno `03-coste-riesgo` imprime el
coste de cada ejecución y lo multiplica por doscientas para dar el mes.

## Las pruebas

Las pruebas usan el grupo `comprobacion` de dependencias, que trae `pytest`:

```bash
uv run --group comprobacion pytest
```

Arrancan el portal en un puerto libre, ejecutan las soluciones de las prácticas,
comprueban que los enunciados fallan con un mensaje claro, revisan el
repositorio y ejecutan los scripts de lección que abren un navegador. Ninguna
prueba llama a un modelo: usan un transporte falso o respuestas escritas a mano.
El flujo del repositorio está en
[`.github/workflows/comprobar.yml`](.github/workflows/comprobar.yml).

## Lo que no está aquí

Las lecciones del curso, sus vídeos y sus capturas; los retos evaluables, con
sus plantillas y sus soluciones; y el proyecto final. Eso está en el campus, en
el [itinerario de inteligencia artificial aplicada](https://certidevs.com/itinerarios/ai-engineering/).

## Licencia

El código se publica con la licencia [MIT](LICENSE), titular CertiDevs. Úsalo,
cópialo y adáptalo.
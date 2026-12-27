# Credenciales: un usuario propio para el agente

`portal_agente.py` arranca el portal con un usuario `agente` que solo puede
consultar y una ruta `/salir` para cerrar sesiones. `entrar.py` pasa la clave al
agente de tres maneras, escrita en la orden, por su nombre o ya dentro de una
sesión, y cuenta cuántas veces aparece en lo que viajó. `sesion.py` guarda la
sesión en un fichero, `direcciones.py` tapa los datos que viajan en la URL y
`cerrar.py` muestra cómo el fichero deja de valer al cerrar la sesión en el
servidor.

Guarda la clave del usuario `agente` en `.env.secrets`, en `PORTAL_CLAVE`, y
arranca antes el portal con usuarios: cópialo a `datos/portal`, porque importa
`servidor`, y ejecútalo desde ahí
(`uv run python datos/portal/portal_agente.py`). `entrar.py` **gasta saldo**,
una tarea por modo; los demás no cuestan nada. La explicación está en la lección
del curso.
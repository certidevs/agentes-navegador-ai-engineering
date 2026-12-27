# Confirmación: una puerta delante de lo irreversible

`puerta.py` parte la tarea en dos herramientas, rellenar y enviar, y delante de
la segunda pregunta en la terminal mostrando lo que hay en el formulario.
`portal_autocompleta.py` arranca en el 8932 una copia del portal que reescribe la
dirección al escribirla, y deja su puerto en `.puerto-alterado`, para ver por qué
conviene leer el formulario antes de aceptar.

Arranca el portal antes, guarda tu clave en `.env` y, para la dirección cambiada,
también `portal_autocompleta.py`, que se copia a `datos/portal` y se ejecuta desde
ahí porque importa `servidor`. Los dos se ejecutan en una terminal de verdad,
porque la puerta pregunta. **Gastan saldo**: una tarea de agente cada uno. La
explicación está en la lección del curso.
# El primer agente de navegador

`agente.py`: un agente de navegador que entra en el portal, pide una recogida y
dice el mensaje de confirmación; al final lee también lo que el portal guardó,
porque la respuesta del agente no es la prueba. `primer-agente.ipynb` trae el
fragmento de la lección sobre el navegador que se queda en la nube, que no se
ejecuta solo.

Arranca el portal antes (`uv run python datos/portal/servidor.py 8931`) y guarda
tu clave en `.env`. **Gasta saldo**: es una tarea de agente con varias vueltas.
La explicación está en la lección del curso.
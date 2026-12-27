# Una prueba repetible

`test_repetible.py` ejecuta veinte veces la misma ruta, cada una con su propia
dirección, en sesiones aisladas. `comprobar_registro.py` comprueba después que el
portal guardó las veinte con sus datos. `diagnosticar.py` guarda una traza de
cada caso lento, para abrirla y ver en qué momento se quedó la página.

Necesitan el portal arrancado y el navegador instalado; las dos primeras pruebas,
también `pytest-playwright` y `pytest-xdist` (`uv add pytest-playwright
pytest-xdist`). Ninguno llama a un modelo: no cuestan nada. La explicación está
en la lección del curso.
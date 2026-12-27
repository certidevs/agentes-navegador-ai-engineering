# Una prueba estable

`test_recogida.py` apunta por rol y nombre y termina comprobando lo que el portal
guardó. `test_mutante.py` es la misma ruta con un localizador obsoleto: falla a
propósito, en un segundo, para ver el mensaje. `demo_pruebas.py` las ejecuta las
dos y enseña la diferencia. `prueba-estable.ipynb` trae el fragmento de la
lección con el localizador que se rompe, que no se ejecuta solo.

Necesitan el portal arrancado, el navegador instalado y `pytest-playwright` en el
entorno (`uv add pytest-playwright`). Ninguno llama a un modelo: no cuestan
nada. La explicación está en la lección del curso.
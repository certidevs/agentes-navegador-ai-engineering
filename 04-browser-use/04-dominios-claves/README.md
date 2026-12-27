# Dominios y claves

`paginas.py` arranca tres páginas de prueba: un aviso, una copia del portal y
una con las credenciales escritas en grande. `claves.py` compara la contraseña
escrita en la tarea con la que se le pasa por su nombre. `dominios.py` manda al
agente a la copia con un modelo de prueba, sin gastar saldo, y muestra los tres
casos: copia prohibida, clave atada al portal y clave sin origen. `foto.py`
enseña lo que el filtro no cubre.

El portal y `paginas.py` tienen que estar arrancados. `dominios.py` no cuesta
nada; `claves.py` y `foto.py` gastan saldo. La explicación está en la lección
del curso.

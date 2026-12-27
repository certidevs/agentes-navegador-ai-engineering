# Aislar la sesión de cada agente

`.codex/config.toml` es la configuración de la lección. `dos_agentes.py` lanza
dos agentes a la vez sobre el mismo portal y lista las cookies que cada uno
termina teniendo. `compartir.py` abre dos clientes contra el mismo perfil
persistente y muestra la queja del segundo: un perfil lo usa una instancia a la
vez. `sesion_prueba.py` hace lo contrario: entra una vez con Playwright, guarda
las cookies en un fichero y se las pasa al agente, y al borrarlo deja el disco
limpio.

Los tres necesitan el portal arrancado en el 8933 (`uv run python
datos/portal/servidor.py 8933`) y el agente de código instalado. `compartir.py`
no llama a ningún modelo; `dos_agentes.py` y `sesion_prueba.py` sí. La
explicación está en la lección del curso.
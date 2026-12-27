#!/usr/bin/env bash
# Leer el árbol de accesibilidad de una instantánea, línea a línea.
#
# Necesita el portal arrancado (uv run python datos/portal/servidor.py 8931) y
# Playwright CLI instalado:
#
#     npm install -g @playwright/cli@latest
#     playwright-cli install-browser
#
# Ejecuta este fichero desde la carpeta del repositorio:
#
#     bash 02-instantanea/02-arbol/arbol.sh

set -euo pipefail

# La lista de envíos. Con "table" la instantánea salerecortada a la tabla.
playwright-cli open http://127.0.0.1:8931/envios/lista
playwright-cli snapshot "table"

# La casilla sin marcar no trae ningún estado.
playwright-cli check "input[aria-label='Seguir BR-24077']"
playwright-cli find "Seguir BR-24077"

# Las referencias (e33, e19...) solo valen en esta sesión: al cambiar de página
# caducan y la herramienta lo dice.
playwright-cli goto http://127.0.0.1:8931/entrar
playwright-cli click e33 || echo "La referencia ya no existe en esta página"

# El rol y el nombre no caducan: se vuelven a pedir la tabla y la referencia, y
# generate-locator la convierte en un localizador de Playwright.
playwright-cli open http://127.0.0.1:8931/envios/lista
playwright-cli snapshot "table"
playwright-cli generate-locator e33

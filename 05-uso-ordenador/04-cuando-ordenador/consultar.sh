#!/usr/bin/env bash
# Consultar un envío por la API del portal, sin modelo y sin navegador.
#
# Necesita el portal arrancado en otra terminal:
#
#     uv run python datos/portal/servidor.py 8931
#
# Ejecuta este fichero desde la carpeta del repositorio:
#
#     bash 05-uso-ordenador/04-cuando-ordenador/consultar.sh

set -euo pipefail

# La consulta que documenta la ayuda del portal: devuelve el estado en JSON.
curl -sS "${PORTAL_URL:-http://127.0.0.1:8931}/api/envios/BR-24077"

# El cambio que pide la lección: la misma consulta para otro envío.
curl -sS "${PORTAL_URL:-http://127.0.0.1:8931}/api/envios/BR-24102"
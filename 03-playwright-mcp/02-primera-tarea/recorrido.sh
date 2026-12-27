#!/usr/bin/env bash
# Leer el recorrido que dejó el agente en la lección.
#
# Guarda el recorrido y ejecuta este script desde la carpeta del repositorio:
#
#     codex exec --trust --json "Entra en http://127.0.0.1:8931/entrar con el
#       usuario brujula y la clave prueba-brujula y pide una recogida para el
#       lunes 5 de enero de 2026: dos bultos en Camino del Refugio 17, Jaca.
#       Cuando termines, copia el texto con el que la página la confirma." \
#       > recorrido.jsonl
#     bash 03-playwright-mcp/02-primera-tarea/recorrido.sh recorrido.jsonl
#
# Necesita jq. No llama a ningún modelo.
set -euo pipefail

RECORRIDO="${1:-recorrido.jsonl}"

echo "== Herramientas que usó el agente"
jq -r 'select(.type=="item.completed" and .item.type=="mcp_tool_call") | .item.tool' \
  "$RECORRIDO"

echo "== Con qué rellena cada campo"
jq -c 'select(.type=="item.completed" and .item.tool=="browser_fill_form")
  | .item.arguments.fields[]' "$RECORRIDO"

echo "== La prueba que la página le devolvió"
jq -r 'select(.type=="item.completed" and .item.type=="mcp_tool_call")
  | .item.result.content[]?.text' "$RECORRIDO" | grep '^await' || true

echo "== Lo que respondió al final"
jq -r 'select(.item.phase=="final_answer") | .item.text' "$RECORRIDO"

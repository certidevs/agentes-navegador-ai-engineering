import sys
from pathlib import Path

from pydantic_ai import ModelMessagesTypeAdapter

guardado = Path(f"ejecuciones/{sys.argv[1]}.json").read_bytes()
for mensaje in ModelMessagesTypeAdapter.validate_json(guardado):
    for parte in mensaje.parts:
        if parte.part_kind != "tool-call":
            continue
        datos = parte.args_as_dict()
        if parte.tool_name == "python":
            print("python:", datos["code"].replace("\n", " | ")[:70])
        else:
            entrega = datos.get("result", datos)
            print(f"{parte.tool_name}, fecha:", entrega.get("fecha", entrega))

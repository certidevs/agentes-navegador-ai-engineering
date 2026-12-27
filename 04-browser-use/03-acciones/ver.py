from funciones import tools

for funcion in tools.functions:
    definicion = funcion.tool_def
    print(definicion.name, "->", definicion.description)
    print("   argumentos:", definicion.parameters_json_schema["properties"])

import asyncio
from datetime import date

from pydantic import BaseModel, Field

from lote import pedir

FALTA = "null si no se ha creado la recogida"


class RecogidaOpcional(BaseModel):
    referencia: str | None = Field(description=FALTA)
    fecha: date | None = Field(description=FALTA)
    texto_leido: str


async def main():
    r, fila = await pedir(11, "31/02/2026", RecogidaOpcional)
    s = r.structured_output
    print("status:", r.status, " success:", r.success, " pasos:", r.steps)
    print("referencia:", s.referencia, " fecha:", s.fecha)
    print("texto leído:", s.texto_leido[:72])
    print("en el servidor:", fila)


asyncio.run(main())

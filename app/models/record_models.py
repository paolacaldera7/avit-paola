from typing import Optional

from pydantic import BaseModel, ConfigDict, Field

# Escala de calificación: 0 a 20. Ajustar si la del equipo es distinta.
NOTA_MIN = 0
NOTA_MAX = 20


class RecordResponse(BaseModel):
    """Lo que la API devuelve de un registro académico."""

    model_config = ConfigDict(from_attributes=True)

    id: int
    id_estudiante: int
    id_materia: int
    calificacion: int


class RecordCreate(BaseModel):
    """Datos para crear un registro. El estudiante y la materia deben existir."""

    id_estudiante: int
    id_materia: int
    calificacion: int = Field(ge=NOTA_MIN, le=NOTA_MAX)


class RecordUpdate(BaseModel):
    """Campos modificables de un registro (todos opcionales)."""

    id_estudiante: Optional[int] = None
    id_materia: Optional[int] = None
    calificacion: Optional[int] = Field(default=None, ge=NOTA_MIN, le=NOTA_MAX)

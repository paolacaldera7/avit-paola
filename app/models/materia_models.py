from datetime import date
from typing import Optional

from pydantic import BaseModel, ConfigDict, Field


class MateriaResponse(BaseModel):
    """Lo que la API devuelve de una materia."""

    model_config = ConfigDict(from_attributes=True)

    id: int
    codigo: str
    nombre: str
    semestre: int
    unidades_credito: int
    prelaciones: str
    start_date: date
    end_date: date


class MateriaCreate(BaseModel):
    """Datos necesarios para crear una materia."""

    codigo: str
    nombre: str
    semestre: int = Field(ge=1)
    unidades_credito: int = Field(ge=1)
    prelaciones: str
    start_date: date
    end_date: date


class MateriaUpdate(BaseModel):
    """Campos modificables de una materia (todos opcionales)."""

    codigo: Optional[str] = None
    nombre: Optional[str] = None
    semestre: Optional[int] = Field(default=None, ge=1)
    unidades_credito: Optional[int] = Field(default=None, ge=1)
    prelaciones: Optional[str] = None
    start_date: Optional[date] = None
    end_date: Optional[date] = None

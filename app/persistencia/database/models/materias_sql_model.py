from datetime import date
from typing import TYPE_CHECKING
from sqlmodel import SQLModel, Field, Relationship

if TYPE_CHECKING:
    from app.persistencia.database.models.estudiante_registro_sql_model import EstudianteRecordSQLModel

class MateriaSQLModel(SQLModel):
    __tablename__ = "materias" #type: ignore

    id: int = Field(primary_key=True)
    codigo: str
    nombre: str
    semestre: int = Field(max_digits=2)
    unidades_credito: int
    prelaciones: str
    start_date: date
    end_date: date

    record: EstudianteRecordSQLModel = Relationship(back_populates="record_estudiante")

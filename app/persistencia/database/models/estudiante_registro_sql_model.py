from typing import TYPE_CHECKING
from sqlmodel import SQLModel, Field, Relationship

if TYPE_CHECKING:
    from app.persistencia.database.models.materias_sql_model import MateriaSQLModel
    from app.persistencia.database.models.user_sql_model import UserSQLModel

class EstudianteRecordSQLModel(SQLModel, table=True):
    __tablename__ = "record_estudiante" # type: ignore

    id: int = Field(primary_key=True)
    id_estudiante: int = Field(foreign_key="users.id")
    id_materia: int = Field(foreign_key="materias.id")
    calificacion: int

    user: UserSQLModel = Relationship(back_populates="record_estudiante")
    materia: MateriaSQLModel = Relationship(back_populates="record_estudiante")

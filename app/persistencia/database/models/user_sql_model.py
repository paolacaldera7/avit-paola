from datetime import datetime, date
from typing import TYPE_CHECKING, Optional
from sqlmodel import SQLModel, Field, Relationship

from app.enums.user_rol_enums import UserRole

if TYPE_CHECKING:
    from app.persistencia.database.models.estudiante_registro_sql_model import EstudianteRecordSQLModel

class UserSQLModel(SQLModel):
    __tablename__ = "users" #type: ignore

    id: int = Field(primary_key=True)
    nombre: str
    apellido:  str
    cedula: int
    correo: str
    fecha_nacimiento: date
    created_at: datetime = Field(default_factory=lambda: datetime.now())
    rol: UserRole = Field(default=UserRole.ESTUDIANTE)
    matricula: str

    record: Optional[list[EstudianteRecordSQLModel]] = Relationship(back_populates="record_estudiante")

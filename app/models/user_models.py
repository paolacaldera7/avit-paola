from pydantic import BaseModel
from datetime import datetime, date
from typing import Optional

from app.enums.user_rol_enums import UserRole
from app.enums.user_rol_enums import UserRole

class UserResponse(BaseModel):
    id: int
    nombre: str
    apellido: str
    cedula: str
    correo: Optional[str] = None
    fecha_nacimiento: date
    created_at: datetime
    rol: UserRole
    matricula: str

class UserCreate(BaseModel):
    nombre: str
    apellido: str
    cedula: str
    correo: Optional[str] = None
    fecha_nacimiento: date
    matricula: str
    rol: UserRole = UserRole.ESTUDIANTE

class UserUpdate(BaseModel):
    nombre: Optional[str] = None
    apellido: Optional[str] = None
    cedula: Optional[str] = None
    correo: Optional[str] = None
    fecha_nacimiento: Optional[date] = None
    matricula: Optional[str] = None
    rol: Optional[UserRole] = None


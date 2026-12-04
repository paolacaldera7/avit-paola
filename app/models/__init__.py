
from app.models.materia_models import MateriaCreate, MateriaResponse, MateriaUpdate
from app.models.record_models import RecordCreate, RecordResponse, RecordUpdate
from app.models.user_models import UserCreate, UserResponse, UserUpdate

__all__ = [
    "UserCreate", "UserUpdate", "UserResponse",
    "MateriaCreate", "MateriaUpdate", "MateriaResponse",
    "RecordCreate", "RecordUpdate", "RecordResponse",
]


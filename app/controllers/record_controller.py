from typing import Optional

from sqlalchemy.ext.asyncio import AsyncSession

from app.controllers.base_controller import AsyncBaseController
from app.controllers import InvalidReferenceError
from app.persistencia.database.models.estudiante_registro_sql_model import EstudianteRecordSQLModel
from app.persistencia.database.models.materias_sql_model import MateriaSQLModel
from app.persistencia.database.models.user_sql_model import UserSQLModel
from app.models.record_models import RecordCreate, RecordResponse, RecordUpdate


class RecordController(
    AsyncBaseController[EstudianteRecordSQLModel, RecordCreate, RecordUpdate, RecordResponse]
):
    def __init__(self, database_session: AsyncSession):
        super().__init__(
            model=EstudianteRecordSQLModel,
            response_schema=RecordResponse,
            database_session=database_session,
        )

    async def _check_references(
        self, id_estudiante: Optional[int], id_materia: Optional[int]
    ) -> None:
        """SQLite no hace cumplir las llaves foráneas por defecto: se validan aquí."""
        if id_estudiante is not None:
            if await self.database_session.get(UserSQLModel, id_estudiante) is None:
                raise InvalidReferenceError(f"No existe el estudiante con id {id_estudiante}")
        if id_materia is not None:
            if await self.database_session.get(MateriaSQLModel, id_materia) is None:
                raise InvalidReferenceError(f"No existe la materia con id {id_materia}")

    async def create(self, data: RecordCreate) -> RecordResponse:
        await self._check_references(data.id_estudiante, data.id_materia)
        return await super().create(data)

    async def update(self, object_id: int, data: RecordUpdate) -> Optional[RecordResponse]:
        await self._check_references(data.id_estudiante, data.id_materia)
        return await super().update(object_id, data)

from typing import Optional

from sqlalchemy.ext.asyncio import AsyncSession

from app.controllers.base_controller import AsyncBaseController
from app.controllers import ResourceInUseError
from app.persistencia.database.models.materias_sql_model import MateriaSQLModel
from app.models.materia_models import MateriaCreate, MateriaResponse, MateriaUpdate


class MateriaController(
    AsyncBaseController[MateriaSQLModel, MateriaCreate, MateriaUpdate, MateriaResponse]
):
    """Hereda todo el CRUD de AsyncBaseController; solo agrega reglas propias de las materias."""

    def __init__(self, database_session: AsyncSession):
        super().__init__(
            model=MateriaSQLModel,
            response_schema=MateriaResponse,
            database_session=database_session,
        )

    async def create(self, data: MateriaCreate) -> MateriaResponse:
        await self._ensure_unique({"codigo": data.codigo})
        return await super().create(data)

    async def update(
        self, object_id: int, data: MateriaUpdate
    ) -> Optional[MateriaResponse]:
        await self._ensure_unique({"codigo": data.codigo}, exclude_id=object_id)
        return await super().update(object_id, data)

    async def delete(self, object_id: int) -> bool:
        materia = await self._get_db_object(object_id)
        if materia is not None and materia.record:
            raise ResourceInUseError("La materia tiene registros académicos asociados")
        return await super().delete(object_id)

    async def get_by_codigo(self, codigo: str) -> Optional[MateriaResponse]:
        materia = await self._find_one(codigo=codigo)
        return None if materia is None else self._serialize(materia) #crear un archivo nuevo en controller llamado: materia_controller.py

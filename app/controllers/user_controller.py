from typing import Optional

from sqlalchemy.ext.asyncio import AsyncSession

from app.controllers.base_controller import AsyncBaseController
from app.controllers import ResourceInUseError
from app.persistencia.database.models.user_sql_model import UserSQLModel
from app.models.user_models import UserCreate, UserResponse, UserUpdate

UNIQUE_FIELDS = ("cedula", "matricula")


class UserController(
    AsyncBaseController[UserSQLModel, UserCreate, UserUpdate, UserResponse]
):
    def __init__(self, database_session: AsyncSession):
        super().__init__(
            model=UserSQLModel,
            response_schema=UserResponse,
            database_session=database_session,
        )

    async def create(self, data: UserCreate) -> UserResponse:
        await self._ensure_unique({f: getattr(data, f) for f in UNIQUE_FIELDS})
        return await super().create(data)

    async def update(self, object_id: int, data: UserUpdate) -> Optional[UserResponse]:
        changes = data.model_dump(exclude_unset=True, exclude_none=True)
        await self._ensure_unique(
            {f: changes.get(f) for f in UNIQUE_FIELDS}, exclude_id=object_id
        )
        return await super().update(object_id, data)

    async def delete(self, object_id: int) -> bool:
        user = await self._get_db_object(object_id)
        if user is not None and user.record:
            raise ResourceInUseError("El usuario tiene registros académicos asociados")
        return await super().delete(object_id)

from pydantic import BaseModel
from sqlmodel import select,func,SQLModel
from sqlalchemy.ext.asyncio import AsyncSession
from typing import Type,List,Optional,Any,Tuple,Union

class AsynBaseController[
      ModelType: SQLModel,
      CreateSchemaType: BaseModel,
      UpdateSchemaType: BaseModel,
      ResponseSchemaType: BaseModel,
]:
    def __init__(self, model: Type[ModelType], database_session: AsyncSession):
        self.model = model
        self.database_session = database_session
        #polimorfismo paramétrico (esta heredando a SQLModel)la clase usersqlmodel puede trabajar de esta manera ya que hereda todos los datos de sqlmodel

        async def __commit_or_rollback(self)-> None:
            try:
                await self.database_session.commit()
            except Exception:
                await self.database_session.rollback()
                raise
            #Ejecuta sesion en la base de datos, donde al ser una Asincrona llama una Asincrona

    def _serialize(self, db_object: ModelType) -> ResponseSchemaType:
        """Convierte el objeto de la base de datos en el esquema Response."""
        return self.response_schema.model_validate(db_object)

    async def _get_db_object(self, object_id: int) -> Optional[ModelType]:
        return await self.database_session.get(self.model, object_id)

    async def _find_one(self, **filters: Any) -> Optional[ModelType]:
        statement = select(self.model)
        for field, value in filters.items():
            statement = statement.where(getattr(self.model, field) == value)
        result = await self.database_session.execute(statement)
        return result.scalars().first()

    async def _ensure_unique(
        self, values: dict[str, Any], exclude_id: Optional[int] = None
    ) -> None:
        """Lanza DuplicateError si algún valor ya lo tiene otro registro."""
        for field, value in values.items():
            if value is None:
                continue
            found = await self._find_one(**{field: value})
            if found is not None and found.id != exclude_id:
                raise (f"Ya existe un registro con {field} = {value!r}")

    # ---------- CREATE ----------
    async def create(self, data: CreateSchemaType) -> ResponseSchemaType:
        db_object = self.model(**data.model_dump())
        self.database_session.add(db_object)
        await self._commit_or_rollback()
        await self.database_session.refresh(db_object)
        return self._serialize(db_object)

    # ---------- READ ----------
    async def get_all(self, skip: int = 0, limit: int = 100) -> list[ResponseSchemaType]:
        statement = select(self.model).offset(skip).limit(limit)
        result = await self.database_session.execute(statement)
        return [self._serialize(obj) for obj in result.scalars().all()]

    async def get_by_id(self, object_id: int) -> Optional[ResponseSchemaType]:
        db_object = await self._get_db_object(object_id)
        if db_object is None:
            return None
        return self._serialize(db_object)

    # ---------- UPDATE ----------
    async def update(
        self, object_id: int, data: UpdateSchemaType
    ) -> Optional[ResponseSchemaType]:
        db_object = await self._get_db_object(object_id)
        if db_object is None:
            return None
        # exclude_unset: solo lo enviado. exclude_none: un null no borra campos obligatorios.
        for key, value in data.model_dump(exclude_unset=True, exclude_none=True).items():
            setattr(db_object, key, value)
        await self._commit_or_rollback()
        await self.database_session.refresh(db_object)
        return self._serialize(db_object)

    # ---------- DELETE ----------
    async def delete(self, object_id: int) -> bool:
        db_object = await self._get_db_object(object_id)
        if db_object is None:
            return False
        await self.database_session.delete(db_object)
        await self._commit_or_rollback()
        return True

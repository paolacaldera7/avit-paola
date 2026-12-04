from typing import AsyncGenerator

from sqlalchemy.ext.asyncio import AsyncSession

from app.persistencia.database.database_manager import DatabaseManager
from app.settings.app_settings import settings

# Única instancia del administrador: main.py y las rutas deben importarla de aquí.
database_manager = DatabaseManager(settings)


async def get_database_session() -> AsyncGenerator[AsyncSession, None]:
    async for session in database_manager.get_session():
        yield session
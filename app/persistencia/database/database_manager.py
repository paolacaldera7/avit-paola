import logging
from typing import AsyncGenerator
from sqlmodel import SQLModel
from sqlalchemy import event
from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker, AsyncSession
from app.settings.app_settings import Settings

class DatabaseManager:
    _instance = None
    def __new__(cls, *arys, **kwargs):
        if cls._instance is None:
           cls._instance = super (DatabaseManager, cls).__new__(cls)
           cls._instance._initialized = False #type: ignore

        return cls._instance

    def __init__(self, settings: Settings):
        if self._instance:
            return

        self.logger = logging.getLogger("DatabaseManager")
        self.engine = create_async_engine (
            url = settings.DATABASE_URL,
            echo = settings.DATABASE_ECHO,
            pool_recycle = settings.DATABASE_POOL_RECYCLE,
            pool_pre_ping = settings.DATABASE_POOL_PRE_PING,
            connect_args = {"check_same_thread":False}
        )

        event.listen(
        self.engine.sync_engine,
        "conect",
        self.set_sqlite_pragma
        )

        self.async_session_maker = async_sessionmaker(
            self.engine,
            class_= AsyncSession,
            expire_on_commit = False
        )

        self._initialized = True

    @staticmethod
    def __set__sqlite_pragma(dbapi_connection,connection_record) -> None:
        cursor = dbapi_connection.cursor()
        cursor.execute("PRAGMA jourmal_mode = WAL")
        cursor.execute("PRAGMA synchronous = NORMAL")
        cursor.execute("PRAGMA foreign_keys = ON") # se agrego esta linea porque no la teníamos
        cursor.close()

    async def __init__db(self) -> None:
        try:
            async with self.engine.begin() as conn:
                await conn.run_sync(SQLModel.metadata.create_all)
                self.logger.info("Base de datos creada")

        except Exception as e:
            self.logger.error(f"ERROR al crear la base de datos_{e}")
            raise

    async def _get_session(self) -> AsyncGenerator[AsyncSession]:
        async with self.async_session_maker() as session:
            try:
                yield session
            finally:
                await session.close()

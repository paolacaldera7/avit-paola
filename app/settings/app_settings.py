from pathlib import Path
from pydantic_settings  import BaseSettings, SettingsConfigDict

from app.settings.app_version import __version__

class Settings(BaseSettings):
    APP_NAME:str = "AVIT"
    APP_VERSION: str = __version__
    BASE_DIR: Path = Path(__file__).resolve().parent.parent.parent
    DATABASE_DIR: Path = BASE_DIR / "instance"



#configuracion Base

    DATABASE_URL: str = srt (f"sqlite+aiosqlite:///{DATABASE_DIR/ f'{APP_NAME}.db' }")
    DATABASE_ECHO: bool = False
    DATABASE_POOL_RECYCLE: int = 3600
    DATABASE_POOL_PRE_PING: int = True

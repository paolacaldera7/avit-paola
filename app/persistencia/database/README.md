#Clase del dia 5/11/26

## Realizacion del codigo database_manager
realizamos los codigos del archivo database_manager.py creamos la clase DatabaseManager, con una instancia

## añadimos otra parte del codigo al archivo app_settings
añadimos la configuracion base de todos los DATABASE del archivo app_settings.py
´´´
    DATABASE_URL: str = srt (f"sqlite+aiosqlite:///{DATABASE_DIR/ f'{APP_NAME}.db' }")
    DATABASE_ECHO: bool = False
    DATABASE_POOL_RECYCLE: int = 3600
    DATABASE_POOL_PRE_PING: int = True
´´´
 ## agregamos constantes para la base de datos
 agregamos las constantes de la base de datos en el archivo database_manager.py

 ´´'

            echo = settings.DATABASE_ECHO,
            pool_recycle = settings.DATABASE_POOL_RECYCLE,
            pool_pre_ping = settings.DATABASE_POOL_PRE_PING,
            connect_args = {"check_same_thread":False}
 
 ´´´
 ## agregamos Async Session Maker
  en el archivo database_manager.py  escribimos el siguiente codigo para que inicialize el gestor de sesiones asíncronas
  
  ´´´
  self.async_session_maker = async_sessionmaker(
        self.engine,
        class_= AsyncSession,
        expire_on_commit = False
  ´´´
## En el mismo archivo agregamos dos PRAGMAS para mejorar su rendimiento y evitar bloqueos por concurrencia

journal_mode = WAL: Activa el registro de escritura previa , permitiendo lecturas y escrituras simultáneas sin bloquear la base de datos 

synchronous = NORMAL : Optimiza las operaciones de escritura reduciendo las esperas innecesarias al disco duro, acelerando el rendimiento general de forma segura

## El __init__db configura la estructura inicial de la base de datos de manera asíncrona:

async with self.engine.begin(): Inicia una transacción asíncrona utilizando el motor de SQLAlchemy

conn.run_sync(SQLModel.metadata.create_all): Crea automáticamente todas las tablas definidas en tus modelos  si aún no existen en la base de datos

## El _get_session provee sesiones asíncronas de manera segura utilizando un generador :

async with self.async_session_maker() as session: Crea una nueva sesión de base de datos dentro de un bloque contextual asíncrono

yield session: Entrega la sesión activa para que pueda ser utilizada en las peticiones
.
Bloque finally: Garantiza que la sesión se cierre de forma correcta y segura (`await session.close()`) al finalizar la operación, incluso si ocurre un error

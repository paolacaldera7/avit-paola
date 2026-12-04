from contextlib import asynccontextmanager
import app.persistencia.database.models  # noqa: F401
from app.persistencia.database.dependencies import database_manager


@app.get("/")
async def inicio():
    return {"mensaje": "Bienvenido al Classroom UNEFA"}

def main():
    print("Hello from avit-francisco!")


if __name__ == "__main__":
    main()

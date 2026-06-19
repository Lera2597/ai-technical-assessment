from sqlalchemy.ext.asyncio import AsyncSession, create_async_engine,async_sessionmaker
from sqlalchemy.orm import DeclarativeBase
# from sqlalchemy.orm import declarative_base
from app.core.config import settings


class Base(DeclarativeBase):
    """Clase base para todos los modelos ORM."""
    pass
print("creando engine", settings.get_env_variable("DATABASE_URL"))
engine = create_async_engine(
    url=settings.get_env_variable("DATABASE_URL"),
    # echo=settings.DB_ECHO,
    # pool_size=settings.DB_POOL_SIZE,
    # max_overflow=settings.DB_MAX_OVERFLOW,
)

AsyncSessionLocal = async_sessionmaker(
    bind=engine,
    # class_=AsyncSession,
    expire_on_commit=False,
)

# Base = declarative_base()


async def get_db() -> AsyncSession:
    """
    Dependencia de FastAPI que entrega una sesión de base de datos
    y la cierra automáticamente al terminar la petición.
    """
    async with AsyncSessionLocal() as session:
        yield session


async def init_db() -> None:
    """
    Crea las tablas en la base de datos si no existen.
    Llamar una vez al iniciar la app (ver main.py).
    Para proyectos en producción, reemplaza esto por migraciones con Alembic.
    """
    print("creando tablas")
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

    print("tablas creadas")

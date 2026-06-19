from fastapi import FastAPI, Depends
from fastapi.concurrency import asynccontextmanager

from app.routers import stt, tts, idp
from app.core.config import settings
from app.core.database import init_db
from app.core.middleware import TrackingMiddleware

from app.core.config import settings

print("nombre de la api key",settings.get_env_variable("API_KEY_HEADER_NAME"))

# from app.models.tracking_model import RequestLog

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Crea las tablas de tracking si no existen al arrancar la app.
    # En producción, reemplaza esto por migraciones con Alembic.
    await init_db()
    yield

app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION,
    description="API para Speech-to-Text, Text-to-Speech e Intelligent Document Processing",
    docs_url="/docs",
    redoc_url="/redoc",
    lifespan=lifespan,# Crea las tablas de tracking si no existen al arrancar la app
)

app.add_middleware(TrackingMiddleware)

app.include_router(stt.router, tags=["STT - Speech to Text"])
app.include_router(tts.router, tags=["TTS - Text to Speech"])
app.include_router(idp.router, prefix="/idp", tags=["IDP - Document Processing"])


@app.get("/health", tags=["Health"])
async def health_check():
    return {"status": "ok", "version": settings.APP_VERSION}

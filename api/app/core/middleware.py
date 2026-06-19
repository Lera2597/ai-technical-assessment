import time
import logging
from datetime import datetime
from starlette.middleware.base import BaseHTTPMiddleware
from starlette.requests import Request
from app.core.database import AsyncSessionLocal
from app.services.tracking_service import TrackingService
from app.schemas.tracking_schema import RequestLogCreate

logger = logging.getLogger("tracking")

_tracking_service = TrackingService()

# Prefijos de rutas que NO queremos trackear (docs, health check, etc.)
EXCLUDED_PATHS = {"/docs", "/redoc", "/openapi.json", "/health", "/favicon.ico"}


class TrackingMiddleware(BaseHTTPMiddleware):
    """
    Middleware global que registra cada petición procesada por la API
    en la tabla `request_logs` de PostgreSQL.

    El "input" (texto, nombre de archivo, etc.) se obtiene de
    `request.state.tracking_input`, que cada router setea explícitamente
    después de leer el body (ver routers/stt.py, tts.py, idp.py).
    Si el router no lo setea, se guarda como None.
    """

    async def dispatch(self, request: Request, call_next):
        if request.url.path in EXCLUDED_PATHS:
            return await call_next(request)

        start_time = time.perf_counter()

        #almacenar el timestamp de la peticion
        timestampRequest = datetime.now()

        request.state.tracking_input = None
        request.state.tracking_input_type = None

        status_code = None
        error_message = None

        try:
            response = await call_next(request)
            status_code = response.status_code
            return response
        except Exception as e:
            error_message = str(e)
            status_code = 500
            raise
        finally:
            duration_ms = (time.perf_counter() - start_time) * 1000
            
            # Armar la RequestLogCreate
            log_data = RequestLogCreate(
                timestamp=timestampRequest,
                endpoint=request.url.path,
                input=getattr(request.state, "tracking_input", None),
                output=getattr(request.state, "tracking_output", None),
                tokens_or_size=getattr(request.state, "tracking_tokens_or_size", None),
                status_code=status_code,
                duration_ms=round(duration_ms, 2)
            )

            
            await self._save_log(
                data=log_data
            )

    async def _save_log(
        self,
        data: RequestLogCreate
    ) -> None:
        try:
            async with AsyncSessionLocal() as db:
                # Guardar el log
                await _tracking_service.log_request(db, data)
        except Exception as e:
            # El tracking nunca debe afectar la respuesta al usuario.
            logger.error(f"No se pudo registrar el tracking: {e}")

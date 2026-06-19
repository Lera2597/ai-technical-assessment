import logging
from sqlalchemy.ext.asyncio import AsyncSession
from app.models.tracking_model import RequestLog
from app.schemas.tracking_schema import RequestLogCreate

logger = logging.getLogger("tracking")


class TrackingService:
    """
    Servicio encargado de persistir el registro de cada petición
    procesada por la API (sistema de tracking).
    """

    async def log_request(self, db: AsyncSession, data: RequestLogCreate) -> RequestLog:
        log_entry = RequestLog(
            timestamp=data.timestamp,
            endpoint=data.endpoint,
            input=data.input,
            output=data.output,
            tokens_or_size=data.tokens_or_size,
            status_code=data.status_code,
            duration_ms=data.duration_ms
        )
        try:
            db.add(log_entry)
            await db.commit()
            await db.refresh(log_entry)
            return log_entry
        except Exception as e:
            # El tracking nunca debe romper la petición principal del usuario.
            # Si falla el guardado del log, solo lo registramos en consola.
            await db.rollback()
            logger.error(f"Error guardando request log: {e}")
            return log_entry

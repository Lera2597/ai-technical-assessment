import uuid
from datetime import datetime, timezone
from sqlalchemy import String, Text, DateTime, Integer
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import Mapped, mapped_column
from app.core.database import Base


class RequestLog(Base):
    """
    Tabla de tracking: registra cada petición procesada por la API.
    """
    __tablename__ = "request_logs"

    id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), primary_key=True, default=uuid.uuid4
    )

    # Timestamp de la petición
    timestamp: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), default=lambda: datetime.now(timezone.utc), index=True
    )

    # Endpoint consumido, ej: "/stt/", "/tts/", "/idp/analyze"
    endpoint: Mapped[str] = mapped_column(String(255), index=True)

    # Input enviado: texto, nombre de archivo, u otro identificador según el tipo de operación
    input: Mapped[str | None] = mapped_column(Text, nullable=True)

    # Output generado: texto transcrito, URL del audio generado, campos extraídos, etc.
    output: Mapped[str | None] = mapped_column(Text, nullable=True)

    # Consumo de tokens (si aplica) o tamaño del archivo procesado
    tokens_or_size: Mapped[int | None] = mapped_column(Integer, nullable=True)

    # Código de estado HTTP de la respuesta
    status_code: Mapped[int | None] = mapped_column(Integer, nullable=True)

    # Tiempo de procesamiento en milisegundos
    duration_ms: Mapped[float | None] = mapped_column(nullable=True)

    def __repr__(self) -> str:
        return f"<RequestLog id={self.id} endpoint={self.endpoint} status={self.status_code}>"

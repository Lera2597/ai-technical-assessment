import uuid
from datetime import datetime
from pydantic import BaseModel, ConfigDict


class RequestLogResponse(BaseModel):
    id: uuid.UUID
    timestamp: datetime
    endpoint: str
    method: str
    input_data: str | None
    input_type: str | None
    status_code: int | None
    duration_ms: float | None
    client_ip: str | None
    error_message: str | None

    model_config = ConfigDict(from_attributes=True)


class RequestLogCreate(BaseModel):
    timestamp: datetime
    endpoint: str
    input: str | None = None
    output: str | None = None
    tokens_or_size: int | None = None
    status_code: int | None = None
    duration_ms: float | None = None

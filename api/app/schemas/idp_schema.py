from pydantic import BaseModel, Field


class IDPResponse(BaseModel):
    message: dict | str = Field(..., description="Resultado del análisis")

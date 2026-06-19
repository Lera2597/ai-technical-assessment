from pydantic import BaseModel, Field
class STTResponse(BaseModel):
    transcribed_text: str | None = Field(None, description="Texto transcrito del audio")
    language: str | None = Field(None, description="Idioma detectado")
    duration: float | None = Field(None, description="Duración del audio en segundos")
    speakers: list[str] | None = Field(None, description="Lista de hablantes identificados")

    model_config = {
        "json_schema_extra": {
            "example": {
                "transcribed_text": "Hola, este es un mensaje de prueba",
                "language": "es",
                "duration": 3.5,
                "speakers": ['{"Speaker 1":{"texto 1", "texto 2"}}', '{"Speaker 2":{"texto 1", "texto 2"}}'],
            }
        }
    }
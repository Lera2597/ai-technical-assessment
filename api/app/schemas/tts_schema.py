from pydantic import BaseModel, Field


class TTSRequestBody(BaseModel):
    text: str = Field("...", description="Texto a convertir en audio")
    model_config = {
        "json_schema_extra": {
            "example": {
                "text": "Hola, este es un mensaje de prueba",
            }
        }
    }

# definir si se van a utilzar o no estas clases ***************
class TTSRequest(BaseModel):
    text: str = Field(..., min_length=1, max_length=5000, description="Texto a convertir en audio")
    language: str = Field("es", description="Idioma (código ISO 639-1)")
    speed: float = Field(1.0, ge=0.5, le=2.0, description="Velocidad de reproducción")

    model_config = {
        "json_schema_extra": {
            "example": {
                "text": "Hola, este es un mensaje de prueba",
                "language": "es",
                "speed": 1.0,
            }
        }
    }
class TTSResponse(BaseModel):
    message: str = Field(..., description="Confirmación del procesamiento")
    audio_base64: str | None = Field(None, description="Audio codificado en base64")
    format: str = Field("mp3", description="Formato del audio generado")
    duration_seconds: float | None = Field(None, description="Duración estimada del audio")

    model_config = {
        "json_schema_extra": {
            "example": {
                "message": "Audio generado exitosamente",
                "audio_base64": "SUQzBAAAAAAAI1RTU0UAAAAP...",
                "format": "mp3",
                "duration_seconds": 2.1,
            }
        }
    }

class TTSRequestDeepgram(BaseModel):
    texto: str = Field(..., description="Texto a convertir en audio")
    modelo: str = Field("aura-2-alvaro-es", description="Modelo de voz a utilizar")

    model_config = {
        "json_schema_extra": {
            "example": {
                "texto": "Hola, este es un mensaje de prueba",
                "modelo": "aura-2-alvaro-es",
            }
        }
    }
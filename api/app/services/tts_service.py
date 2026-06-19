from http.client import HTTPException
from app.schemas.tts_schema import TTSRequest, TTSRequestDeepgram
from app.core.exceptions import TextProcessingError
from app.core.config import settings

from pydantic import BaseModel, Field
from deepgram import AsyncDeepgramClient


class TTSResult(BaseModel):
    audio_bytes: bytes
    # format: str = "mp3"
    # duration_seconds: float | None = None
    
class TTSService:
    """
    Servicio de Text-to-Speech.
    Este servicio utiliza la API de Deepgram para convertir texto en audio.
    """
    async def synthesize(self, request: TTSRequestDeepgram) -> any:
        if not request.texto.strip():
            raise TextProcessingError("El texto no puede estar vacío.")
        try:
            deepgramClient = AsyncDeepgramClient(api_key=settings.get_env_variable("DEEPGRAM_API_KEY"))
            print("cliente creado")
            async for chunk in deepgramClient.speak.v1.audio.generate(
            text=request.texto,
            model=request.modelo,
            ):
                yield chunk
        except Exception as e:
            print(e)
            raise TextProcessingError(str(e))


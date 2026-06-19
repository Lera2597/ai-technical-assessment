from fastapi import APIRouter, Depends, UploadFile, File
from app.core.security import verify_api_key
from app.schemas.stt_schema import STTResponse
from app.services.stt_service import STTService
from app.models.audio_model import AudioFile

router = APIRouter(dependencies=[Depends(verify_api_key)])
@router.post(
    "/stt",
    response_model=STTResponse,
    summary="Speech to Text",
    description=(
        "Recibe un archivo de audio y retorna el texto transcrito. "
        "Formatos soportados: mp3, wav. Máximo 25 MB."
    ),
)
async def speech_to_text(
    audio: UploadFile = File(..., description="Archivo de audio"),
) -> STTResponse:
    
    service = STTService()
    content = await audio.read()
    audio_file = AudioFile(
        filename=audio.filename or "audio",
        content_type=audio.content_type or "audio/mpeg",
        size_bytes=len(content),
        content=content,
    )
    result = await service.transcribe(audio_file)
    return result

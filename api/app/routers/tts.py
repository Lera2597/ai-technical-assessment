from fastapi import APIRouter,Depends
from app.schemas.tts_schema import TTSRequestDeepgram, TTSRequestBody
from app.services.tts_service import TTSService
from fastapi.responses import StreamingResponse
from app.core.security import verify_api_key

router = APIRouter(dependencies=[Depends(verify_api_key)])
@router.post(
    "/tts",
    # response_model=StreamingResponse,
    summary="Text to Speech",
    description=(
        "Recibe un texto y retorna el audio generado en base64. "
        "Soporta selección de idioma y velocidad de reproducción."
    ),
)
async def text_to_speech(voz: str, body: TTSRequestBody) -> StreamingResponse:
    modelo = "aura-2-" + voz.lower() + "-es"
    request = TTSRequestDeepgram(texto=body.text, modelo=modelo)
    service = TTSService()

    return StreamingResponse(
            service.synthesize(request),
            media_type="audio/mpeg",
            headers={
                "Content-Disposition": 'attachment; filename="audio.mp3"'
            }
        )


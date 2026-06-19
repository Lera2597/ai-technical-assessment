from app.models.audio_model import AudioFile
from app.core.exceptions import AudioProcessingError, UnsupportedFormatError
from app.schemas.stt_schema import STTResponse
from app.core.config import settings
from deepgram import AsyncDeepgramClient



class STTService:
    """
    Servicio de Speech-to-Text.
    Este servicio se encarga de procesar archivos de audio.
    """
    async def transcribe(self, audio: AudioFile) -> STTResponse:
        if not audio.is_valid_format:
            raise UnsupportedFormatError(
                f"Formato '{audio.content_type}' no soportado. "
                "Usa: mp3, wav, ogg, webm, m4a, flac"
            )
        if not audio.is_valid_size:
            raise AudioProcessingError(
                f"El archivo ({audio.size_mb:.1f} MB) supera el límite de 25 MB."
            )
        try:
            deepgramClient = AsyncDeepgramClient(api_key=settings.get_env_variable("DEEPGRAM_API_KEY"))
            print("Cliente creado, iniciando transcripción...")
            response = await deepgramClient.listen.v1.media.transcribe_file(
                request=audio.content,
                model="nova-3",
                detect_language=True,
                diarize=True,
                smart_format=True,
                paragraphs=True,
            )

            stt_response = STTResponse()
            stt_response.transcribed_text = str(response.results.channels[0].alternatives[0].transcript)
            stt_response.language = str(response.results.channels[0].detected_language)
            stt_response.duration = float(response.metadata.duration)
            response = response.results.channels[0].alternatives[0].paragraphs.dict()
            speakers_texts = {}
            for paragraph in response["paragraphs"]:
                speaker = paragraph["speaker"]
                texto = [sentence["text"] for sentence in paragraph["sentences"]]

                if speaker not in speakers_texts:
                    speakers_texts[speaker] = []
                speakers_texts[speaker].extend(texto)

            stt_response.speakers = [
                    {f"Speaker {speaker}": textos}
                    for speaker, textos in speakers_texts.items()
                ]
            
            return stt_response
    
        except Exception as e:
            print(f"Error durante la transcripción: {e}")
            raise AudioProcessingError(str(e))
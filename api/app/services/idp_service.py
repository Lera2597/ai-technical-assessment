import base64
from openai import AzureOpenAI
import json
from app.models.image_model import ImageFile
from app.core.exceptions import ImageProcessingError, UnsupportedFormatError
from app.schemas.idp_schema import IDPResponse
from app.core.config import settings

class IDPService:
    """
    Este servicio se encarga de analizar imágenes de documentos, extraer texto y campos estructurados.
    """
    async def analyze(self, image: ImageFile) -> IDPResponse:
        if not image.is_valid_format:
            raise UnsupportedFormatError(
                f"Formato '{image.content_type}' no soportado. "
                "Usa: jpg, png"
            )
        if not image.is_valid_size:
            raise ImageProcessingError(
                f"La imagen ({image.size_mb:.1f} MB) supera el límite de 10 MB."
            )
        try:
            
            clientAzureOpenAI = AzureOpenAI(
                api_key=settings.get_env_variable("AZURE_OPENAI_KEY"),
                api_version="2024-10-21",
                azure_endpoint=settings.get_env_variable("AZURE_OPENAI_ENDPOINT"),
            )

            imagen_base64 = base64.b64encode(image.content).decode("utf-8")
            extension = image.filename.split(".")[-1].lower()
            tipos = {"jpg": "jpeg", "jpeg": "jpeg", "png": "png"}
            media_type = f"image/{tipos.get(extension, 'jpeg')}"

            prompt = """Rol: Actúa como un sistema experto en Intelligent Document Processing (IDP) y extracción de datos de identidad para KYC (Know Your Customer).

            #     Tarea: Analiza la imagen del documento de identidad provisto. Identifica qué tipo de documento es (Cédula de ciudadanía, Pasaporte, Licencia de conducción o Desconocido) y extrae la información de manera estrictamente estructurada en formato JSON.

            #     Reglas de extracción:

            #     1.Si el campo no es visible, está borroso o no aplica para ese documento, asígnale obligatoriamente el valor null. No inventes datos.

            #     2.Normaliza las fechas al formato AAAA-MM-DD (ej. 1995-08-25).

            #     3.Limpia los nombres y apellidos de caracteres extraños o saltos de línea.

            #     4.Devuelve ÚNICAMENTE el objeto JSON, sin envolverlo en bloques de código (como ```json) ni agregar texto de saludo o despedida. """
            
            respuesta = clientAzureOpenAI.chat.completions.create(
                model=settings.get_env_variable("AZURE_OPENAI_DEPLOYMENT"),  # Nombre del deployment en Azure
                response_format={ "type": "json_object" },
                messages=[
                    {
                        "role": "user",
                        "content": [
                            {
                                "type": "image_url",
                                "image_url": {
                                    "url": f"data:{media_type};base64,{imagen_base64}"
                                }
                            },
                            {
                                "type": "text",
                                "text": prompt
                            }
                        ]
                    }
                ],
                temperature=0,
                max_completion_tokens=1000
            )
            
            return IDPResponse(message=json.loads(respuesta.choices[0].message.content))
        
        except Exception as e:
            print(f"Error durante el análisis de la imagen: {str(e)}")
            raise ImageProcessingError(str(e))

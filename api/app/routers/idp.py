from fastapi import APIRouter, UploadFile, File, Depends
from app.core.security import verify_api_key
from app.schemas.idp_schema import IDPResponse
from app.services.idp_service import IDPService
from app.models.image_model import ImageFile

router = APIRouter(dependencies=[Depends(verify_api_key)])

@router.post(
    "/analyze",
    response_model=IDPResponse,
    summary="Analyze Document Image",
    description=(
        "Recibe una imagen de documento y retorna el texto extraído y campos estructurados. "
        "Formatos soportados: jpg, png. Máximo 10 MB."
    ),
)
async def analyze_document(
    image: UploadFile = File(..., description="Imagen del documento"),
) -> IDPResponse:
    
    service = IDPService()
    content = await image.read()
    image_file = ImageFile(
        filename=image.filename or "image",
        content_type=image.content_type or "image/jpeg",
        size_bytes=len(content),
        content=content,
    )
    print(f"Received file: {image_file.filename}, size: {image_file.size_bytes} bytes, type: {image_file.content_type}")
    result = await service.analyze(image_file)
    return result

import secrets
from fastapi import Security, HTTPException, status
from fastapi.security import APIKeyHeader
from app.core.config import settings

_api_key_header = APIKeyHeader(name=settings.get_env_variable("AUTH_API_KEY_HEADER_NAME"), auto_error=False)


async def verify_api_key(api_key: str | None = Security(_api_key_header)) -> str:
    """
    Dependencia que valida la API key enviada en el header HTTP.
    Úsala con `Depends(verify_api_key)` en cualquier router que quieras proteger.
    """
    if api_key is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail=f"Falta el header '{settings.get_env_variable('API_KEY_HEADER_NAME')}' con la API key.",
        )

    # secrets.compare_digest evita timing attacks al comparar strings
    if not secrets.compare_digest(api_key, settings.get_env_variable("AUTH_API_KEY")):
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="API key inválida.",
        )

    return api_key

from pydantic_settings import BaseSettings
import os
from pathlib import Path
from dotenv import load_dotenv


# ruta_raiz = Path(__file__).parent.parent.parent.parent
# ruta_env = ruta_raiz / "infra" / ".env"
# load_dotenv(dotenv_path=ruta_env)
load_dotenv()




class Settings(BaseSettings):
    APP_NAME: str = "Audio & Document Processing API"
    APP_VERSION: str = "1.0.0"
    DEBUG: bool = False

    # STT
    STT_MAX_AUDIO_SIZE_MB: int = 25

    # TTS
    TTS_DEFAULT_LANGUAGE: str = "es"
    TTS_DEFAULT_SPEED: float = 1.0

    # IDP
    IDP_MAX_IMAGE_SIZE_MB: int = 10

    def get_env_variable(self, variable_name: str) -> str:
        return os.getenv(variable_name, "No existe la variable")
    class Config:
        env_file = ".env"
        case_sensitive = True


settings = Settings()

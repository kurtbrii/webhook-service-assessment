from typing import List
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    """Application configuration settings"""

    # CORS settings
    ALLOWED_ORIGINS: List[str] = ["http://localhost:3000", "http://localhost:8080"]

    # Application settings
    APP_NAME: str = "Webhook Service"
    DEBUG: bool = True

    class Config:
        env_file = ".env"


settings = Settings()

# /api/core/config.py

from pydantic_settings import BaseSettings
from typing import Optional


class Settings(BaseSettings):
    PROJECT_NAME: str = "AI Content Generator"
    API_VERSION: str = "v1"

    # Database
    POSTGRES_HOST: str = "localhost"
    POSTGRES_PORT: str = "5432"
    POSTGRES_DB: str = "aicontentdb"
    POSTGRES_USER: str = "postgres"
    POSTGRES_PASSWORD: str = "password"

    # LLM Keys (optional for later)
    OPENAI_API_KEY: Optional[str] = None
    GROQ_API_KEY: Optional[str] = None

    class Config:
        env_file = ".env"  # load from .env file


# Instantiate settings globally
settings = Settings()

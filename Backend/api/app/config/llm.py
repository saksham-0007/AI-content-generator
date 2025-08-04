# /app/config/llm.py
import os
from pydantic import BaseSettings

class LLMConfig(BaseSettings):
    LLM_PROVIDER: str = os.getenv("LLM_PROVIDER", "openai")
    LLM_API_KEY: str = os.getenv("LLM_API_KEY")
    MODEL_NAME: str = os.getenv("MODEL_NAME", "gpt-4")
    TIMEOUT: int = 60  # request timeout in seconds
    MAX_RETRIES: int = 3

    class Config:
        env_file = ".env"
        env_file_encoding = 'utf-8'

llm_config = LLMConfig()

# Usage Example:
# from app.config.llm import llm_config
# print(llm_config.LLM_PROVIDER)

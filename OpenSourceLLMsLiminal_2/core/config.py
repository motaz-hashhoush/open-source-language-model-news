from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    APP_NAME: str = "Arabic News Analysis API"
    VERSION: str = "1.0.0"
    MODEL_NAME: str = "Qwen/Qwen3-0.6B"
    MAX_TOKENS: int = 150
    VALID_CATEGORIES: list = [
        "فن", "عسكري", "دولي", "بيئة", "تكنولوجيا", "صحة",
        "اقتصاد", "رياضة", "اجتماعي", "ثقافة", "تعليم", "محلي", "سياسة"
    ]
    
    class Config:
        env_file = ".env"

settings = Settings()

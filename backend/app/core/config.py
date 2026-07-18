"""
Application configurations schema parser.
Loads environment variables safely using Pydantic Settings.
"""
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    PROJECT_NAME: str = "VisionAttend"
    VERSION: str = "1.0.0"
    DEBUG: bool = True
    
    # Secrets & Cryptography
    JWT_SECRET: str = "dev-secret-key-visionattend-2026"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 120
    
    # Database URL
    DATABASE_URL: str = "sqlite:///./visionattend.db"
    
    # Microservice endpoints
    AI_SERVICE_URL: str = "http://localhost:8001"
    
    class Config:
        env_file = ".env"
        env_file_encoding = 'utf-8'
        extra = "ignore"

settings = Settings()

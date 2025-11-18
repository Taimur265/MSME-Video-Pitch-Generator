from pydantic_settings import BaseSettings
from typing import Optional
import os


class Settings(BaseSettings):
    # Application
    APP_NAME: str = "MSME Video Pitch Generator"
    APP_VERSION: str = "1.0.0"
    DEBUG: bool = False

    # Server
    HOST: str = "0.0.0.0"
    PORT: int = 8000

    # Database
    DATABASE_URL: str = "postgresql+asyncpg://postgres:postgres@localhost:5432/msme_video_pitch"
    DATABASE_SYNC_URL: str = "postgresql://postgres:postgres@localhost:5432/msme_video_pitch"

    # JWT Authentication
    SECRET_KEY: str = "your-secret-key-change-in-production"
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30
    REFRESH_TOKEN_EXPIRE_DAYS: int = 7

    # Claude API
    ANTHROPIC_API_KEY: Optional[str] = None
    CLAUDE_MODEL: str = "claude-sonnet-4-20250514"

    # Google Veo API
    GOOGLE_API_KEY: Optional[str] = None
    VEO_MODEL: str = "veo-3.1"

    # Cloud Storage
    GCS_BUCKET_NAME: Optional[str] = None
    GCS_CREDENTIALS_PATH: Optional[str] = None
    AWS_ACCESS_KEY_ID: Optional[str] = None
    AWS_SECRET_ACCESS_KEY: Optional[str] = None
    AWS_S3_BUCKET: Optional[str] = None
    AWS_REGION: str = "us-east-1"

    # Redis (for Celery)
    REDIS_URL: str = "redis://localhost:6379/0"

    # File Upload
    MAX_UPLOAD_SIZE_MB: int = 50
    ALLOWED_EXTENSIONS: list = [".pdf", ".png", ".jpg", ".jpeg", ".webp"]

    # Video Generation
    DEFAULT_VIDEO_LENGTH_SECONDS: int = 30
    MAX_VIDEO_LENGTH_SECONDS: int = 120

    # Pricing (in PKR)
    PRICE_PER_VIDEO_SHORT: int = 2000  # 30 seconds
    PRICE_PER_VIDEO_MEDIUM: int = 3500  # 60 seconds
    PRICE_PER_VIDEO_LONG: int = 5000  # 120 seconds

    # Payment Gateways
    JAZZCASH_MERCHANT_ID: Optional[str] = None
    JAZZCASH_PASSWORD: Optional[str] = None
    EASYPAISA_MERCHANT_ID: Optional[str] = None
    STRIPE_SECRET_KEY: Optional[str] = None

    # CORS
    CORS_ORIGINS: list = ["http://localhost:3000", "http://localhost:5173"]

    class Config:
        env_file = ".env"
        case_sensitive = True


settings = Settings()

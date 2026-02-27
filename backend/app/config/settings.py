from typing import List, Optional

from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    # Server
    HOST: str = "0.0.0.0"
    PORT: int = 8000
    ENVIRONMENT: str = "development"
    DEBUG: bool = True

    # Database
    DATABASE_URL: str = "postgresql+asyncpg://healthpulse_user:healthpulse_pass@localhost:25432/healthpulse"

    # Redis
    REDIS_URL: str = "redis://localhost:26379"

    # Security
    SECRET_KEY: str = "change-this-in-production"
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 1440
    REFRESH_TOKEN_EXPIRE_DAYS: int = 30

    # CORS
    CORS_ORIGINS: List[str] = ["http://localhost:3000", "http://localhost:8080"]

    # Terra API
    TERRA_API_KEY: str = ""
    TERRA_DEV_ID: str = ""
    TERRA_WEBHOOK_SECRET: str = ""
    TERRA_USE_MOCK: bool = True
    TERRA_MOCK_SCENARIO: str = "healthy"
    TERRA_MOCK_SEED: Optional[int] = None

    # Anthropic Claude API
    ANTHROPIC_API_KEY: str = ""
    CLAUDE_MODEL: str = "claude-sonnet-4-20250514"
    CLAUDE_MAX_TOKENS: int = 4096

    # Analysis
    ANALYSIS_WINDOW_DAYS: int = 14
    ANALYSIS_INTERVAL_HOURS: int = 6
    RISK_NOTIFICATION_THRESHOLD: str = "moderate"

    model_config = {"env_file": ".env", "env_file_encoding": "utf-8"}


settings = Settings()

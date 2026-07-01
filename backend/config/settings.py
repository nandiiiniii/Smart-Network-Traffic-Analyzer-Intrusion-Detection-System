from functools import lru_cache

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", extra="ignore")

    project_name: str = "SNTA-IDS"
    environment: str = "development"
    log_level: str = "INFO"
    secret_key: str = Field(default="change-me-before-production")
    algorithm: str = "HS256"
    access_token_expire_minutes: int = 15
    refresh_token_expire_days: int = 7
    allowed_origins: str = "http://localhost:5173"
    database_url: str = "sqlite+aiosqlite:///./snta_ids.db"
    redis_url: str = "redis://localhost:6379/0"
    ml_model_path: str = "ml/saved_models/random_forest.joblib"
    ml_confidence_threshold: float = 0.75
    packet_capture_limit: int = 10000
    default_capture_interface: str | None = None
    rate_limit_per_minute: int = 120

    @property
    def cors_origins(self) -> list[str]:
        return [origin.strip() for origin in self.allowed_origins.split(",") if origin.strip()]


@lru_cache
def get_settings() -> Settings:
    return Settings()

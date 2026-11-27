from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    # Local MVP default: SQLite. Production/docker: postgresql+psycopg://...
    database_url: str = "sqlite:///./finedu_erp.db"
    jwt_secret: str = "change-me-in-production-finedu-mvp"
    jwt_algorithm: str = "HS256"
    access_token_expire_minutes: int = 60 * 12
    cors_origins: str = "http://localhost:3000,http://localhost:3001,http://127.0.0.1:3000,http://127.0.0.1:3001"
    blind_index_key: str = "mvp-blind-index-key-change-me"
    upload_dir: str = "uploads"


@lru_cache
def get_settings() -> Settings:
    return Settings()

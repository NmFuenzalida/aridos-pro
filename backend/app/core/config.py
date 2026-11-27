from pathlib import Path

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_name: str = "SaaS Aridos API"
    environment: str = "dev"
    database_url: str = "postgresql+psycopg://postgres:postgres@127.0.0.1:55432/saas_aridos"

    jwt_secret: str = ""
    jwt_refresh_secret: str = ""
    jwt_algorithm: str = "HS256"
    access_token_minutes: int = 15
    refresh_token_minutes: int = 60 * 24 * 7

    # Redis configuration
    redis_url: str = "redis://localhost:6379/0"

    # S3/MinIO configuration
    s3_endpoint: str = "http://localhost:9000"
    s3_access_key: str = ""
    s3_secret_key: str = ""
    s3_bucket: str = "saas-aridos-docs"

    model_config = SettingsConfigDict(
        env_file=Path(__file__).resolve().parents[2] / ".env",
        env_file_encoding="utf-8",
    )


settings = Settings()

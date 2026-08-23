"""Configuration for dev-cli-dashboard."""

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_prefix="DEVCLI_", env_file=".env")

    # Server
    host: str = "127.0.0.1"
    port: int = 8000
    reload: bool = True

    # Database
    database_url: str = "sqlite:///./devcli.db"

    # Email (for magic link auth)
    smtp_host: str = "smtp.gmail.com"
    smtp_port: int = 587
    smtp_user: str = ""
    smtp_password: str = ""
    from_email: str = "noreply@dev-cli.com"

    # JWT
    secret_key: str = "change-me-in-production"

    # App
    app_name: str = "dev-cli"
    app_url: str = "http://localhost:8000"


settings = Settings()

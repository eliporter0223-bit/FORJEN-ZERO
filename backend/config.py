from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):

    # Application information
    APP_NAME: str = "Forjen Zero"
    APP_VERSION: str = "0.1.0"
    APP_DESCRIPTION: str = "AI-Powered Technology Intelligence Platform"

    # Database configuration
    DATABASE_URL: str | None = None

    # Authentication Config
    JWT_SECRET_KEY: str
    JWT_ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30
    BOOTSTRAP_SECRET: str | None = None

    # Configuration file settings
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore"
    )


# Create a centralized settings instance
settings = Settings()


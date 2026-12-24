from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    google_books_api_key: str

    model_config = SettingsConfigDict(
        env_file=".env",
        extra="ignore"
    )

settings = Settings()
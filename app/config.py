from pydantic import SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env")
    postgres_password: SecretStr
    gemini_api_key: SecretStr
    gemini_model: str = "gemini-3.5-flash-lite"


settings = Settings()
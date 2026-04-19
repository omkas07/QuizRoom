from pydantic_settings import BaseSettings,  SettingsConfigDict
from pathlib import Path
from pydantic import Field

BASE_DIR = Path(__file__).resolve().parent
ENV_FILE = BASE_DIR/".env"

class Settings(BaseSettings):
    DB_USER: str = Field(alias="DB_USER")
    DB_PASS: str = Field(alias="DB_PASS")
    DB_HOST: str = Field(alias="DB_HOST")
    DB_PORT: int = Field(alias="DB_PORT")
    DB_NAME: str = Field(alias="DB_NAME")

    OPENAI_API_KEY: str = Field(alias="OPENAI_API_KEY")

    model_config = SettingsConfigDict(
        env_file=ENV_FILE,
        env_file_encoding="utf-8",
        extra="ignore")

settings = Settings()
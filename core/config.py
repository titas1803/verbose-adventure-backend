from typing import List
from pydantic_settings import BaseSettings
from pydantic import field_validator


class Settings(BaseSettings):
    ALLOWED_ORIGINS: str = "*"
    API_PREFIX: str = "/api"
    DATABASE_URL: str = ""
    DEBUG: bool = False
    OPENAI_API_KEY: str = ""

    @field_validator("ALLOWED_ORIGINS")
    @classmethod
    def parse_allowed_origins(cls, v: str) -> List[str]:
        return v.split(",") if v else []

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"
        case_sensitive = True


settings = Settings()

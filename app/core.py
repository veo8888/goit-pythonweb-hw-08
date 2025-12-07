from functools import lru_cache
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    DATABASE_URL: str  # database URL from environment

    class Config:
        env_file = ".env"  # load environment variables
        extra = "allow"  # allow extra variables in .env


@lru_cache()
def get_settings() -> Settings:
    # cached settings to avoid reloading multiple times
    return Settings()

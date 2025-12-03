import os
from pydantic_settings import BaseSettings
from functools import lru_cache

# Get absolute path to .env file in backend directory
_env_file_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), ".env")

# Check if running in production (Fly.io volume mount exists)
_is_production = os.path.isdir("/data")

# Default paths based on environment
_default_db_url = "sqlite:////data/eatsight.db" if _is_production else "sqlite:///./eatsight.db"
_default_upload_dir = "/data/uploads" if _is_production else os.path.join(os.path.dirname(__file__), "uploads")


class Settings(BaseSettings):
    DATABASE_URL: str = _default_db_url
    SECRET_KEY: str = "your-secret-key-here-change-in-production"
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30
    XAI_API_KEY: str = ""
    UPLOAD_DIR: str = _default_upload_dir

    class Config:
        env_file = _env_file_path


@lru_cache()
def get_settings():
    return Settings()

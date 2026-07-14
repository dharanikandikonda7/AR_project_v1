from pydantic_settings import BaseSettings, SettingsConfigDict
from pydantic import model_validator
from typing import Optional


class Settings(BaseSettings):
    PROJECT_NAME: str = "ARVision Backend"
    API_V1_STR: str = "/api/v1"
    
    SECRET_KEY: str
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30
    REFRESH_TOKEN_EXPIRE_DAYS: int = 7
    
    DATABASE_URL: str
    
    SUPABASE_URL: str
    SUPABASE_KEY: str
    SUPABASE_STORAGE_BUCKET_IMAGES: str = "images"
    SUPABASE_STORAGE_BUCKET_VIDEOS: str = "videos"
    
    GOOGLE_CLIENT_ID: Optional[str] = None
    GOOGLE_CLIENT_SECRET: Optional[str] = None
    GITHUB_CLIENT_ID: Optional[str] = None
    GITHUB_CLIENT_SECRET: Optional[str] = None

    model_config = SettingsConfigDict(env_file=".env", env_ignore_empty=True, extra="ignore")

    @model_validator(mode="after")
    def validate_config(self):
        if not self.DATABASE_URL.startswith("postgresql+asyncpg://") and not self.DATABASE_URL.startswith("sqlite+aiosqlite://"):
            raise ValueError("DATABASE_URL must start with postgresql+asyncpg:// or sqlite+aiosqlite://")
        if not self.SUPABASE_URL.startswith("http"):
            raise ValueError("SUPABASE_URL must be a valid URL starting with http")
        if not self.SUPABASE_KEY:
            raise ValueError("SUPABASE_KEY must not be empty")
        if len(self.SECRET_KEY) < 32:
            raise ValueError("SECRET_KEY must be at least 32 characters long")
        return self


settings = Settings()

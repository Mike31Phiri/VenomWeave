from pydantic_settings import BaseSettings, SettingsConfigDict
from typing import List
import json

class Settings(BaseSettings):
    DATABASE_URL: str = "postgresql://user:password@localhost:5432/venomweave"
    REDIS_URL: str = "redis://localhost:6379/0"
    SECRET_KEY: str = "replace-this-with-a-secure-random-key"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30
    
    GITHUB_APP_ID: str = ""
    GITHUB_APP_PRIVATE_KEY: str = ""
    GITHUB_WEBHOOK_SECRET: str = ""
    
    CORS_ORIGINS: str = '["http://localhost:3000"]'

    @property
    def cors_origins_list(self) -> List[str]:
        try:
            return json.loads(self.CORS_ORIGINS)
        except Exception:
            return ["http://localhost:3000"]

    model_config = SettingsConfigDict(env_file=".env")

settings = Settings()

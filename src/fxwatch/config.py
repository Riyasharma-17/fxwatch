# central control room for project settings(api,req timeout etc)

import os

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    base_url: str = "https://api.frankfurter.dev/v2"
    timeout: float = Field(default=10.0, gt=0)
    max_concurrency: int = Field(default=5, ge=1, le=5)

    model_config = SettingsConfigDict(
        env_prefix="FXWATCH_",
        env_file=".env",
        extra="ignore",
    )


settings = Settings()

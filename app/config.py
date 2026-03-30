"""
Central configuration and settings for the Research Agent Queue API.
Loads values from .env file and provides typed, validated access.
"""

from pathlib import Path
from typing import Literal

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """
    Application settings loaded from environment variables / .env file.
    """

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
        extra="ignore",
    )

    # Environment / deployment mode
    FASTAPI_ENV: Literal["development", "production", "testing"] = "development"

    # Security
    API_KEY: str = Field(
        default="change-this-very-secure-key-1234567890",
        description="Secret key used by Telegram bot and worker(s) to authenticate requests",
    )

    # Paths (relative to project root unless overridden)
    PROJECT_ROOT: Path = Path(__file__).resolve().parent.parent

    DATA_DIR: Path = Field(default_factory=lambda: Path("data"))
    DB_FILENAME: str = "instructions.db"
    IMAGES_SUBDIR: str = "images"
    LOGS_SUBDIR: str = "logs"

    # Computed paths (do not set these directly in .env)
    DB_PATH: Path = Field(default=None)           # set in model_post_init
    IMAGES_DIR: Path = Field(default=None)        # set in model_post_init
    LOGS_DIR: Path = Field(default=None)          # set in model_post_init

    # Optional: if the worker should notify user via Telegram after finishing
    TELEGRAM_BOT_TOKEN: str | None = None
    TELEGRAM_API_BASE: str = "https://api.telegram.org/bot"

    # Server / uvicorn related (mostly for dev)
    HOST: str = "0.0.0.0"
    PORT: int = 8000

    def model_post_init(self, __context) -> None:
        """Compute derived paths after loading env values"""
        self.DATA_DIR = self.PROJECT_ROOT / self.DATA_DIR
        self.DB_PATH = self.DATA_DIR / self.DB_FILENAME
        self.IMAGES_DIR = self.DATA_DIR / self.IMAGES_SUBDIR
        self.LOGS_DIR = self.DATA_DIR / self.LOGS_SUBDIR

        # Ensure directories exist (safe to call multiple times)
        self.DATA_DIR.mkdir(exist_ok=True)
        self.IMAGES_DIR.mkdir(exist_ok=True)
        self.LOGS_DIR.mkdir(exist_ok=True)


# Singleton instance — import and use this everywhere
settings = Settings()


# Quick debug helper
if settings.FASTAPI_ENV == "development":
    print("Loaded settings:")
    print(f"  FASTAPI_ENV    : {settings.FASTAPI_ENV}")
    print(f"  DB_PATH        : {settings.DB_PATH}")
    print(f"  IMAGES_DIR     : {settings.IMAGES_DIR}")
    print(f"  API_KEY (len)  : {len(settings.API_KEY)} chars")
    print(f"  Has Telegram   : {bool(settings.TELEGRAM_BOT_TOKEN)}")
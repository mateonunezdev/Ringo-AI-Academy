from pathlib import Path

from pydantic import field_validator
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_prefix="RINGO_ACADEMY_", env_file=".env", extra="ignore"
    )

    database_path: Path = Path("./data/academy.db")
    api_host: str = "127.0.0.1"
    api_port: int = 8765
    allowed_origins: str = "http://127.0.0.1:4175,http://localhost:4175"
    ollama_enabled: bool = False
    ollama_url: str = "http://127.0.0.1:11434"
    ollama_model: str = ""
    # Optional, explicitly opt-in HTTP adapter for a separately configured
    # Ringo endpoint. Disabled by default; no filesystem dependency, no secrets.
    ringo_adapter_enabled: bool = False
    ringo_adapter_url: str = ""
    ringo_adapter_timeout: float = 5.0

    @field_validator("database_path")
    @classmethod
    def _expand_database_path(cls, value: Path) -> Path:
        return value.expanduser().resolve()

    @property
    def origin_list(self) -> list[str]:
        return [origin.strip() for origin in self.allowed_origins.split(",") if origin.strip()]

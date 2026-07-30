from pydantic_settings import BaseSettings,SettingsConfigDict
from pathlib import Path
class Settings(BaseSettings):
    

    # Database settings
    APP_NAME: str
    APP_VERSION: str
    WORKSPACE_DIR: str
    LOG_LEVEL: str = "INFO"

    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8")

    @property
    def workspace_path(self) -> Path:
        return Path(self.WORKSPACE_DIR).resolve()

settings = Settings()
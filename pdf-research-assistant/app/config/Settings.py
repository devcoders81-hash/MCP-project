from pydantic_settings import BaseSettings,SettingsConfigDict
from dotenv import load_dotenv
from pathlib import Path
#load_dotenv()
BASE_DIR = Path(__file__).resolve().parents[2]

class Settings(BaseSettings):
    APP_NAME: str
    STORAGE_PATH:Path
    MAX_FILE_SIZE_MB:int
    ALLOWED_FILE_TYPES:str
    LOG_LEVEL:str
    CHUNK_SIZE:int
    CHUNK_OVERLAP:int
    EMBEDDING_MODEL:str
    CHROMA_PATH:str
    COLLECTION_NAME:str
    GROQ_API_KEY:str
    GROQ_MODEL:str
    CROSS_ENCODER_MODEL:str
    EMBEDDING_BATCH_SIZE:int
    model_config = SettingsConfigDict(env_file=BASE_DIR /".env", env_file_encoding="utf-8")
    #model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8")

settings = Settings()

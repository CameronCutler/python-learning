from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    app_name: str = "Library Search API"
    app_description: str = "A properly structured FastAPI App for searching library books"
    app_version: str = "0.1.0"
    debug: bool = True

    class Config:
        env_file = ".env"

settings = Settings()
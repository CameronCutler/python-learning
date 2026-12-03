from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    app_name: str = "My First Structured FastAPI App"
    app_description: str = "A properly structured FastAPI App"
    app_version: str = "0.1.0"
    debug: bool = True

    class Config:
        env_file = ".env"

settings = Settings()
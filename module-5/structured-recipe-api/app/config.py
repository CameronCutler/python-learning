from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    app_name: str = "Recipes FastAPI App"
    app_description: str = "A properly structured FastAPI App for storing and managing recipes"
    app_version: str = "0.1.0"

    class Config:
        env_file = ".env"

settings = Settings()
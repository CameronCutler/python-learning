from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    app_name: str = "Contact Book API"
    app_description: str = "A properly structured FastAPI App for managing contacts"
    app_version: str = "0.1.0"
    debug: bool = True

    class Config:
        env_file = ".env"

settings = Settings()
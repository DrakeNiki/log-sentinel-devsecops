from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    app_name: str = "Log Sentinel Security Pipeline"
    debug_mode: bool = False

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"

settings = Settings()
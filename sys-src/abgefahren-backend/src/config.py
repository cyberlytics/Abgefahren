from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    vag_api_url: str = "https://start.vag.de/dm"
    vag_api_key: str = ""
    sync_interval_seconds: int = 300
    

    class Config:
        env_file = ".env"
        extra = "ignore"

settings = Settings()
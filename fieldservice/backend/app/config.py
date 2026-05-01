from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    database_url: str = "sqlite:///./fieldservice.db"
    redis_url: str = "redis://localhost:6379/0"
    osrm_url: str | None = None

    class Config:
        env_file = ".env"


def get_settings() -> Settings:
    return Settings()

from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    app_name: str = "Sistema Académico API"
    app_version: str = "1.0.0"
    # SQLite para desarrollo — Semana 10: cambia a PostgreSQL
    database_url: str = "sqlite:///./academico.db"

    class Config:
        env_file = ".env"

settings = Settings()

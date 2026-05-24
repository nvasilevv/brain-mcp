from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    qdrant_host: str = "http://localhost:6333"
    collection_name: str = "my_thoughts"
    api_key: str = ""

    couchdb_url: str = "http://couchdb:5984"
    couchdb_user: str = ""
    couchdb_password: str = ""
    couchdb_db: str = "obsidian"
    obsidian_passphrase: str = ""

    class Config:
        env_file = ".env"


settings = Settings()


def validate_runtime_settings() -> None:
    required = {
        "API_KEY": settings.api_key,
        "COUCHDB_USER": settings.couchdb_user,
        "COUCHDB_PASSWORD": settings.couchdb_password,
        "OBSIDIAN_PASSPHRASE": settings.obsidian_passphrase,
    }
    missing = [name for name, value in required.items() if not value]
    if missing:
        raise RuntimeError(f"Missing required settings: {', '.join(missing)}")

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8")

    ollama_url: str = "http://localhost:11434"
    ollama_model: str = "qwen2.5:7b-instruct-q4_K_M"
    oracle_dsn: str = ""
    oracle_user: str = ""
    oracle_password: str = ""
    chroma_path: str = "./data/chroma"
    admin_key: str = "change-me-in-production"
    cors_origin: str = "http://localhost:8080"
    similarity_threshold: float = 0.4
    top_k_chunks: int = 3


settings = Settings()

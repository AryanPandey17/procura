from functools import lru_cache

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_env: str = "development"
    frontend_url: str = "http://localhost:5173"
    backend_url: str = "http://localhost:8000"
    mock_mode: bool = True

    openai_api_key: str | None = None
    openai_chat_model: str = "gpt-4.1-mini"
    openai_embedding_model: str = "text-embedding-3-small"
    google_api_key: str | None = None
    gemini_model: str = "gemini-2.5-flash"
    groq_api_key: str | None = None
    groq_model: str = "llama-3.3-70b-versatile"
    anthropic_api_key: str | None = None
    anthropic_model: str | None = None

    supabase_url: str | None = None
    supabase_anon_key: str | None = None
    supabase_service_role_key: str | None = None
    supabase_jwt_secret: str | None = None
    database_url: str | None = None

    tavily_api_key: str | None = None
    serper_api_key: str | None = None
    cohere_api_key: str | None = None

    langchain_tracing_v2: bool = True
    langchain_api_key: str | None = None
    langchain_project: str = "ai-procurement-platform"

    secret_key: str = Field(default="replace_with_a_long_random_secret")
    encryption_key: str = Field(default="replace_with_a_valid_encryption_key")

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    @property
    def missing_required_config(self) -> list[str]:
        if self.mock_mode:
            return []
        required = {
            "OPENAI_API_KEY": self.openai_api_key,
            "SUPABASE_URL": self.supabase_url,
            "SUPABASE_SERVICE_ROLE_KEY": self.supabase_service_role_key,
            "DATABASE_URL": self.database_url,
            "SECRET_KEY": self.secret_key if self.secret_key != "replace_with_a_long_random_secret" else None,
            "ENCRYPTION_KEY": self.encryption_key
            if self.encryption_key != "replace_with_a_valid_encryption_key"
            else None,
        }
        return [name for name, value in required.items() if not value]

    def integration_status(self) -> dict[str, str]:
        return {
            "openai": "configured" if self.openai_api_key else "missing",
            "supabase": "configured" if self.supabase_url else "missing",
            "tavily": "configured" if self.tavily_api_key else "missing",
            "serper": "configured" if self.serper_api_key else "missing",
            "cohere": "configured" if self.cohere_api_key else "missing",
            "langsmith": "configured" if self.langchain_api_key else "missing",
            "mock": "configured" if self.mock_mode else "disabled",
        }

    @property
    def allowed_cors_origins(self) -> list[str]:
        origins = {
            self.frontend_url.rstrip("/"),
            "http://localhost:5173",
            "http://127.0.0.1:5173",
            "http://localhost:5174",
            "http://127.0.0.1:5174",
        }
        return sorted(origins)


@lru_cache
def get_settings() -> Settings:
    return Settings()

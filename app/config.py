import os
import secrets
from pathlib import Path
from typing import Optional

from dotenv import load_dotenv

env_path = Path(".") / ".env"
load_dotenv(dotenv_path=env_path)
from enum import Enum


class ENV(Enum):
    DEVELOPMENT = "development"
    PRODUCTION = "production"
    TESTING = "testing"


ENVIRONMENT = ENV(os.getenv("ENV", ENV.PRODUCTION.value))


def _load_jwt_secret_key() -> str:
    """Return a strong JWT signing key.

    The key must be supplied via the JWT_SECRET_KEY environment variable and be
    high-entropy (>= 32 chars). Outside production we fall back to an ephemeral
    cryptographically-secure key so local runs work without weakening prod.
    """
    key = os.getenv("JWT_SECRET_KEY")
    if key and len(key) >= 32:
        return key
    if ENVIRONMENT == ENV.PRODUCTION:
        raise RuntimeError(
            "JWT_SECRET_KEY must be set to a high-entropy value (>= 32 chars) in production"
        )
    # Non-production convenience only: never a low-entropy/numeric default.
    return secrets.token_urlsafe(48)


class Settings:
    JWT_SECRET_KEY = _load_jwt_secret_key()
    CHEF_USERNAME = os.getenv("CHEF_USERNAME", "chef")

    JWT_VERIFY_SIGNATURE = os.getenv("JWT_VERIFY_SIGNATURE")

    POSTGRES_USER: str = os.getenv("POSTGRES_USER", "postgres")
    # Never ship a hardcoded credential default: require it from the environment/secret store.
    POSTGRES_PASSWORD = os.getenv("POSTGRES_PASSWORD")
    POSTGRES_SERVER: str = os.getenv("POSTGRES_SERVER", "localhost")
    POSTGRES_PORT: str = os.getenv("POSTGRES_PORT", 5432)
    POSTGRES_DB: str = os.getenv("POSTGRES_DB", "restaurant")

    TITLE: str = "RESTaurant API"
    DESCRIPTION: str = (
        "RESTaurant API - a restaurant ordering and menu management service."
    )
    VERSION: str = "1.0.0"

    # Allow switching between Postgres (default) and in-memory SQLite.
    # This keeps Postgres as the default behavior while enabling
    # self-contained in-memory runs when DB_BACKEND=memory is set.
    DB_BACKEND: str = os.getenv("DB_BACKEND", "postgres")

    @property
    def DATABASE_URL(self) -> str:
        if self.DB_BACKEND == "memory":
            return "sqlite://"
        # Treat connection-string components as trusted config only; URL-encode
        # user/password and coerce the port to int to prevent connection-string
        # parameter pollution if any component is ever influenced by untrusted input.
        from urllib.parse import quote_plus

        user = quote_plus(self.POSTGRES_USER or "")
        password = quote_plus(self.POSTGRES_PASSWORD or "")
        return (
            f"postgresql://{user}:{password}@"
            f"{self.POSTGRES_SERVER}:{int(self.POSTGRES_PORT)}/{self.POSTGRES_DB}"
        )

    @property
    def SERVER_URL(self) -> str:
        return "http://localhost:8091/"

    @property
    def SERVERS(self) -> list[dict]:
        return [{"url": self.SERVER_URL, "description": self.SERVER_DESCRIPTION}]

    @property
    def ROOT_PATH(self) -> str:
        return ""

    @property
    def SERVER_DESCRIPTION(self) -> str:
        return "Local API server"


settings = Settings()

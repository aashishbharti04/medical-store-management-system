"""Application configuration.

Configuration is environment-driven (12-factor). Secrets never live in
source; they are read from environment variables (optionally loaded from a
local ``.env`` file via python-dotenv). A safe SQLite default keeps the app
runnable with zero setup, while ``DATABASE_URL`` lets you point at MySQL.
"""

from __future__ import annotations

import os
import secrets
from pathlib import Path

from dotenv import load_dotenv

load_dotenv()

BASE_DIR = Path(__file__).resolve().parent.parent
INSTANCE_DIR = BASE_DIR / "instance"


def _bool(env_value: str | None, default: bool = False) -> bool:
    if env_value is None:
        return default
    return env_value.strip().lower() in {"1", "true", "yes", "on"}


class Config:
    """Base configuration shared by every environment."""

    # Sessions / CSRF. In production a real SECRET_KEY MUST be provided;
    # a random per-process fallback avoids crashing dev but invalidates
    # sessions on restart (intentionally noisy).
    SECRET_KEY = os.environ.get("SECRET_KEY") or secrets.token_hex(32)

    # Database — SQLite by default, MySQL (or anything SQLAlchemy supports)
    # via DATABASE_URL.
    SQLALCHEMY_DATABASE_URI = os.environ.get(
        "DATABASE_URL", f"sqlite:///{INSTANCE_DIR / 'medstore.db'}"
    )
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    SQLALCHEMY_ENGINE_OPTIONS = {"pool_pre_ping": True}

    # Security hardening for cookies.
    SESSION_COOKIE_HTTPONLY = True
    SESSION_COOKIE_SAMESITE = "Lax"
    SESSION_COOKIE_SECURE = _bool(os.environ.get("SESSION_COOKIE_SECURE"), False)
    WTF_CSRF_TIME_LIMIT = 3600

    # Rate limiting (login brute-force protection).
    RATELIMIT_STORAGE_URI = os.environ.get("RATELIMIT_STORAGE_URI", "memory://")
    RATELIMIT_DEFAULT = "300 per hour"

    JSON_SORT_KEYS = False


class DevelopmentConfig(Config):
    DEBUG = True


class TestingConfig(Config):
    TESTING = True
    DEBUG = False
    SQLALCHEMY_DATABASE_URI = "sqlite:///:memory:"
    WTF_CSRF_ENABLED = False
    RATELIMIT_ENABLED = False


class ProductionConfig(Config):
    DEBUG = False
    SESSION_COOKIE_SECURE = _bool(os.environ.get("SESSION_COOKIE_SECURE"), True)


_CONFIGS = {
    "development": DevelopmentConfig,
    "testing": TestingConfig,
    "production": ProductionConfig,
}


def get_config(name: str | None = None) -> type[Config]:
    """Resolve a config class from a name or the FLASK_ENV variable."""
    name = (name or os.environ.get("FLASK_ENV", "development")).lower()
    return _CONFIGS.get(name, DevelopmentConfig)

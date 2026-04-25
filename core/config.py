import os
from dataclasses import dataclass, field

try:
    from dotenv import load_dotenv  # type: ignore
except Exception:  # pragma: no cover
    load_dotenv = None

if load_dotenv is not None:
    # Load `.env` once at import time so config reads work in every entrypoint.
    # `override=False` means real environment variables still win.
    load_dotenv(override=False)

def _get_int(name: str, default: int) -> int:
    value = os.getenv(name)
    if value is None or value == "":
        return default
    try:
        return int(value)
    except ValueError:
        return default

@dataclass
class Config:
    MODEL_NAME: str = field(default_factory=lambda: os.getenv("MODEL_NAME", "llama3"))
    LOG_LEVEL: str = field(default_factory=lambda: os.getenv("LOG_LEVEL", "INFO"))
    MAX_HISTORY: int = field(default_factory=lambda: _get_int("MAX_HISTORY", 5))
    ENV: str = field(default_factory=lambda: os.getenv("ENV", "dev"))
    OLLAMA_BIN: str = field(default_factory=lambda: os.getenv("OLLAMA_BIN", "ollama"))
    OLLAMA_TIMEOUT_SEC: int = field(default_factory=lambda: _get_int("OLLAMA_TIMEOUT_SEC", 300))

config = Config()

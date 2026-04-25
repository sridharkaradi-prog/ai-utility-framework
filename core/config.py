import os
from dataclasses import dataclass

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
    MODEL_NAME: str = os.getenv("MODEL_NAME", "llama3")
    LOG_LEVEL: str = os.getenv("LOG_LEVEL", "INFO")
    MAX_HISTORY: int = _get_int("MAX_HISTORY", 5)
    ENV: str = os.getenv("ENV", "dev")
    OLLAMA_BIN: str = os.getenv("OLLAMA_BIN", "ollama")
    OLLAMA_TIMEOUT_SEC: int = _get_int("OLLAMA_TIMEOUT_SEC", 60)

config = Config()

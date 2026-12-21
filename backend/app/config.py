import os
from dotenv import load_dotenv
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
ENV_PATH = BASE_DIR / ".env"

load_dotenv(ENV_PATH)

def get_required_env(name: str) -> str:
    env_var = os.getenv(name)
    if not env_var:
        raise RuntimeError(f"Missing required environment variable: {name}")
    return env_var

try:
    DB_PORT = int(get_required_env("DB_PORT"))
except ValueError as exc:
    raise RuntimeError("DB_PORT must be a valid integer") from exc

if not 1 <= DB_PORT <= 65535:
    raise RuntimeError("DB_PORT must be between 1 and 65535")

DB_HOST = get_required_env("DB_HOST")
# DB_PORT = int(get_required_env("DB_PORT"))
DB_NAME = get_required_env("DB_NAME")
DB_USER = get_required_env("DB_USER")
DB_PASSWORD = get_required_env("DB_PASSWORD")
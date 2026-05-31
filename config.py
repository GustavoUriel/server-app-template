"""Application configuration loaded from environment variables."""
import os
from pathlib import Path
from urllib.parse import quote_plus

from dotenv import load_dotenv

load_dotenv()

ROOT_DIR = Path(__file__).resolve().parent


# ── App ───────────────────────────────────────────────────────────────────────
APP_NAME = os.getenv("APP_NAME", "My Flask App")


# ── Flask ───────────────────────────────────────────────────────────────────────
SECRET_KEY = os.getenv("SECRET_KEY", "dev-secret-key-change-in-prod")
PORT = int(os.getenv("PORT", "8000"))


# ── Runtime files (JSON, imágenes, uploads) ───────────────────────────────────
# Mismo path lógico en Windows (./instance) y en Docker (/app/instance vía volumen).
_instance = Path(os.getenv("INSTANCE_DIR", "instance"))
INSTANCE_DIR = _instance if _instance.is_absolute() else ROOT_DIR / _instance
INSTANCE_DIR.mkdir(parents=True, exist_ok=True)


# ── Database ────────────────────────────────────────────────────────────────────
DB_HOST = os.getenv("DB_HOST", "localhost")
DB_PORT = os.getenv("DB_PORT", "3306")
DB_USER = os.getenv("DB_USER", "root")
DB_PASSWORD = os.getenv("DB_PASSWORD", "")
DB_NAME = os.getenv("DB_NAME", "my_flask_app")

DB_URL = (
    f"mysql+pymysql://{quote_plus(DB_USER)}:{quote_plus(DB_PASSWORD)}"
    f"@{DB_HOST}:{DB_PORT}/{DB_NAME}"
)
DB_SERVER_URL = (
    f"mysql+pymysql://{quote_plus(DB_USER)}:{quote_plus(DB_PASSWORD)}"
    f"@{DB_HOST}:{DB_PORT}/"
)


# ── Google OAuth ────────────────────────────────────────────────────────────────
GOOGLE_CLIENT_ID = os.getenv("GOOGLE_CLIENT_ID")
GOOGLE_CLIENT_SECRET = os.getenv("GOOGLE_CLIENT_SECRET")


# ── Bootstrap ───────────────────────────────────────────────────────────────────
DEFAULT_ADMIN_EMAIL = os.getenv("DEFAULT_ADMIN_EMAIL", "").strip()


# ── Reverse proxy (nginx) ───────────────────────────────────────────────────────
BEHIND_PROXY = os.getenv("BEHIND_PROXY", "").lower() in ("1", "true", "yes")

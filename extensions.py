"""Shared Flask extensions and engines (single source of truth)."""
import logging

from authlib.integrations.flask_client import OAuth
from flask_login import LoginManager
from sqlalchemy import create_engine

import config

logger = logging.getLogger("my_flask_app")
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
)

engine = create_engine(config.DB_URL, pool_pre_ping=True, pool_recycle=3600)

login_manager = LoginManager()
login_manager.login_view = "auth.login_page"
login_manager.login_message = "Por favor iniciá sesión para continuar."
login_manager.login_message_category = "info"

oauth = OAuth()


def register_google_oauth():
    """Register Google provider. Call after `oauth.init_app(app)`."""
    return oauth.register(
        name="google",
        client_id=config.GOOGLE_CLIENT_ID,
        client_secret=config.GOOGLE_CLIENT_SECRET,
        server_metadata_url=(
            "https://accounts.google.com/.well-known/openid-configuration"
        ),
        client_kwargs={"scope": "openid email profile"},
    )

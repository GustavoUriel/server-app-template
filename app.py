"""Flask application entry point.

Módulos incluidos en el template:
    config.py      → variables de entorno
    extensions.py  → engine, oauth, login_manager
    db/            → único módulo que habla con MySQL
    storage.py     → paths bajo instance/ (runtime files)
    auth/          → User + decoradores
    routes/        → blueprints (public, auth, admin_users)

Este archivo sólo crea la app, registra extensiones/blueprints,
corre el bootstrap de la DB y expone `app` para gunicorn.
"""
import os

from flask import Flask
from werkzeug.middleware.proxy_fix import ProxyFix

import config
from auth import load_user_from_session
from db.schema import init_db
from extensions import login_manager, oauth, register_google_oauth
from routes import ALL_BLUEPRINTS


def create_app() -> Flask:
    app = Flask(__name__)
    app.secret_key = config.SECRET_KEY

    login_manager.init_app(app)
    login_manager.user_loader(load_user_from_session)

    oauth.init_app(app)
    register_google_oauth()

    @app.context_processor
    def inject_config():
        return {"config": config}

    with app.app_context():
        init_db()

    for bp in ALL_BLUEPRINTS:
        app.register_blueprint(bp)

    if config.BEHIND_PROXY:
        app.wsgi_app = ProxyFix(
            app.wsgi_app, x_for=1, x_proto=1, x_host=1, x_prefix=1
        )

    return app


app = create_app()


if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=int(os.getenv("PORT", str(config.PORT))),
        debug=True,
    )

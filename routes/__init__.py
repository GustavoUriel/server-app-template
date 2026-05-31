"""Blueprints de la app."""
from .public import bp as public_bp
from .auth_bp import bp as auth_bp
from .admin_users_bp import bp as admin_users_bp


ALL_BLUEPRINTS = [
    public_bp,
    auth_bp,
    admin_users_bp,
]

__all__ = ["ALL_BLUEPRINTS"]

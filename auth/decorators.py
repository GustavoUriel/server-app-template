"""Decoradores de autorización."""
from functools import wraps

from flask import abort
from flask_login import current_user, login_required


def admin_required(fn):
    @wraps(fn)
    @login_required
    def wrapper(*args, **kwargs):
        if not getattr(current_user, "is_admin", False):
            abort(403)
        return fn(*args, **kwargs)
    return wrapper

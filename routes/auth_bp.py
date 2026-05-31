"""Login con Google OAuth + logout."""
from flask import Blueprint, flash, redirect, render_template, session, url_for
from flask_login import current_user, login_required, login_user, logout_user

from auth import User
from db import users as users_repo
from extensions import oauth


bp = Blueprint("auth", __name__)


@bp.route("/login")
def login_page():
    if current_user.is_authenticated:
        return redirect(url_for("public.dashboard"))
    return render_template("login.html")


@bp.route("/auth/google")
def auth_google():
    redirect_uri = url_for("auth.auth_callback", _external=True)
    return oauth.google.authorize_redirect(redirect_uri)


@bp.route("/auth/callback")
def auth_callback():
    try:
        token = oauth.google.authorize_access_token()
    except Exception:
        flash("Error al autenticar con Google. Intentá de nuevo.", "error")
        return redirect(url_for("auth.login_page"))

    userinfo = token.get("userinfo")
    if not userinfo:
        flash("No se pudo obtener información del usuario.", "error")
        return redirect(url_for("auth.login_page"))

    email = (userinfo.get("email") or "").lower()
    if not users_repo.is_allowed(email):
        flash("Tu cuenta no está autorizada para acceder.", "error")
        return redirect(url_for("auth.login_page"))

    user = User(
        id=userinfo["sub"],
        name=userinfo.get("name", ""),
        email=email,
        picture=userinfo.get("picture"),
        is_admin=users_repo.is_admin(email),
    )
    session["user_data"] = {
        "id": user.id,
        "name": user.name,
        "email": user.email,
        "picture": user.picture,
        "is_admin": user.is_admin,
    }
    login_user(user, remember=True)
    return redirect(url_for("public.dashboard"))


@bp.route("/logout")
@login_required
def logout():
    logout_user()
    session.clear()
    flash("Cerraste sesión correctamente.", "success")
    return redirect(url_for("public.index"))

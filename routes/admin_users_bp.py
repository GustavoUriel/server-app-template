"""Panel de administración de usuarios autorizados (/admin_users)."""
from flask import Blueprint, flash, redirect, render_template, request, url_for
from flask_login import current_user

from auth import admin_required
from db import users as users_repo


bp = Blueprint("admin_users", __name__)


@bp.route("/admin_users", methods=["GET", "POST"])
@admin_required
def panel():
    if request.method == "POST":
        action = request.form.get("action", "")
        if action == "add":
            email = (request.form.get("email") or "").strip()
            is_admin = request.form.get("is_admin") == "1"
            if not email:
                flash("Ingresá un email.", "error")
            elif users_repo.add(email, is_admin_user=is_admin):
                flash(f"Usuario {email} agregado.", "success")
            else:
                flash(f"El email {email} ya existe.", "error")
        return redirect(url_for("admin_users.panel"))

    return render_template(
        "admin_users.html",
        users=users_repo.list_all(),
    )


@bp.route("/admin_users/<int:user_id>/delete", methods=["POST"])
@admin_required
def delete_user(user_id):
    users = {u["id"]: u for u in users_repo.list_all()}
    user = users.get(user_id)
    if not user:
        flash("Usuario no encontrado.", "error")
        return redirect(url_for("admin_users.panel"))

    if user["email"].lower() == current_user.email.lower():
        flash("No podés eliminar tu propia cuenta.", "error")
        return redirect(url_for("admin_users.panel"))

    if user["is_admin"] and users_repo.count_admins() <= 1:
        flash("No podés eliminar al único administrador.", "error")
        return redirect(url_for("admin_users.panel"))

    users_repo.remove(user_id)
    flash(f"Usuario {user['email']} eliminado.", "success")
    return redirect(url_for("admin_users.panel"))


@bp.route("/admin_users/<int:user_id>/toggle-admin", methods=["POST"])
@admin_required
def toggle_admin(user_id):
    users = {u["id"]: u for u in users_repo.list_all()}
    user = users.get(user_id)
    if not user:
        flash("Usuario no encontrado.", "error")
        return redirect(url_for("admin_users.panel"))

    new_admin = not bool(user["is_admin"])
    if not new_admin and user["email"].lower() == current_user.email.lower():
        flash("No podés quitarte el rol de administrador a vos mismo.", "error")
        return redirect(url_for("admin_users.panel"))

    if not new_admin and users_repo.count_admins() <= 1:
        flash("Debe quedar al menos un administrador.", "error")
        return redirect(url_for("admin_users.panel"))

    users_repo.set_admin(user_id, new_admin)
    role = "administrador" if new_admin else "usuario"
    flash(f"{user['email']} ahora es {role}.", "success")
    return redirect(url_for("admin_users.panel"))

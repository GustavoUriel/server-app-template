"""Repository: app_users (allowlist de cuentas autorizadas)."""
from sqlalchemy import text

from extensions import engine


def list_all() -> list[dict]:
    with engine.connect() as conn:
        rows = conn.execute(text(
            "SELECT id, email, is_admin, created_at "
            "FROM app_users ORDER BY email"
        ))
        return [dict(r._mapping) for r in rows]


def is_allowed(email: str) -> bool:
    if not email:
        return False
    with engine.connect() as conn:
        row = conn.execute(
            text("SELECT 1 FROM app_users WHERE LOWER(email) = :e LIMIT 1"),
            {"e": email.lower()},
        ).fetchone()
        return row is not None


def is_admin(email: str) -> bool:
    if not email:
        return False
    with engine.connect() as conn:
        row = conn.execute(
            text(
                "SELECT is_admin FROM app_users "
                "WHERE LOWER(email) = :e LIMIT 1"
            ),
            {"e": email.lower()},
        ).fetchone()
        return bool(row and row[0])


def add(email: str, *, is_admin_user: bool = False) -> bool:
    """Insert user. Returns True if a new row was created."""
    email = (email or "").strip().lower()
    if not email:
        return False
    with engine.begin() as conn:
        result = conn.execute(
            text(
                "INSERT IGNORE INTO app_users (email, is_admin) "
                "VALUES (:e, :admin)"
            ),
            {"e": email, "admin": 1 if is_admin_user else 0},
        )
        return result.rowcount > 0


def remove(user_id: int) -> bool:
    with engine.begin() as conn:
        result = conn.execute(
            text("DELETE FROM app_users WHERE id = :id"),
            {"id": user_id},
        )
        return result.rowcount > 0


def set_admin(user_id: int, is_admin_user: bool) -> bool:
    with engine.begin() as conn:
        result = conn.execute(
            text("UPDATE app_users SET is_admin = :admin WHERE id = :id"),
            {"id": user_id, "admin": 1 if is_admin_user else 0},
        )
        return result.rowcount > 0


def count_admins() -> int:
    with engine.connect() as conn:
        return conn.execute(
            text("SELECT COUNT(*) FROM app_users WHERE is_admin = 1")
        ).scalar() or 0

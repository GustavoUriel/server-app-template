"""Database schema bootstrap.

Idempotent: creates the DB / tables only if missing.
"""
from sqlalchemy import create_engine, text

import config
from extensions import engine, logger


def _create_database(conn) -> None:
    conn.execute(text(
        f"CREATE DATABASE IF NOT EXISTS `{config.DB_NAME}` "
        f"CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci"
    ))


def _ensure_tables() -> bool:
    try:
        with engine.begin() as conn:
            conn.execute(text("""
                CREATE TABLE IF NOT EXISTS app_users (
                    id         INT AUTO_INCREMENT PRIMARY KEY,
                    email      VARCHAR(255) NOT NULL UNIQUE,
                    is_admin   TINYINT(1) NOT NULL DEFAULT 0,
                    created_at DATETIME DEFAULT CURRENT_TIMESTAMP
                ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci
            """))
        logger.info("init_db: tablas verificadas / creadas OK")
        return True
    except Exception as e:
        logger.warning(f"init_db: no se pudieron crear las tablas – {e}")
        return False


def _seed_admin() -> None:
    """Inserta el admin por defecto si la tabla está vacía."""
    if not config.DEFAULT_ADMIN_EMAIL:
        return
    try:
        with engine.begin() as conn:
            count = conn.execute(
                text("SELECT COUNT(*) FROM app_users")
            ).scalar() or 0
            if count == 0:
                conn.execute(
                    text(
                        "INSERT INTO app_users (email, is_admin) "
                        "VALUES (:e, 1)"
                    ),
                    {"e": config.DEFAULT_ADMIN_EMAIL.lower()},
                )
                logger.info(
                    f"init_db: admin por defecto creado "
                    f"({config.DEFAULT_ADMIN_EMAIL})"
                )
    except Exception as e:
        logger.warning(f"init_db: no se pudo crear el admin por defecto – {e}")


def init_db() -> None:
    """Crea base y tablas faltantes. Llamado al arrancar la app."""
    try:
        server_engine = create_engine(config.DB_SERVER_URL, pool_pre_ping=True)
        with server_engine.begin() as conn:
            _create_database(conn)
        server_engine.dispose()
        logger.info(f"init_db: base `{config.DB_NAME}` verificada / creada OK")
    except Exception as e:
        logger.warning(
            f"init_db: no se pudo crear la base `{config.DB_NAME}` "
            f"como `{config.DB_USER}` – {e}. "
            "Asegurate que la base exista o concedé CREATE a este usuario."
        )

    if _ensure_tables():
        _seed_admin()

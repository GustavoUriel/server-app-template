"""Pytest configuration and shared fixtures."""
import os

import pytest

# Evitar conexión real a mariadb durante tests unitarios.
os.environ.setdefault("DB_HOST", "127.0.0.1")
os.environ.setdefault("DB_NAME", "test_db")
os.environ.setdefault("DB_USER", "test_user")
os.environ.setdefault("DB_PASSWORD", "test")
os.environ.setdefault("SECRET_KEY", "test-secret-key")
os.environ.setdefault("BEHIND_PROXY", "false")
os.environ.setdefault("DEFAULT_ADMIN_EMAIL", "admin@example.com")


@pytest.fixture()
def app():
    from app import create_app
    return create_app()


@pytest.fixture()
def client(app):
    return app.test_client()

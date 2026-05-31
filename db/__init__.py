"""Database layer (schema + repositories).

This package is the **only** module that talks to the database.
Routes must never import sqlalchemy directly.
"""
from extensions import engine

__all__ = ["engine"]

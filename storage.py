"""Helpers for runtime files under config.INSTANCE_DIR."""
from pathlib import Path

import config


def instance_path(*parts: str) -> Path:
    """Build a path under INSTANCE_DIR. Creates parent dirs if needed."""
    path = config.INSTANCE_DIR.joinpath(*parts)
    path.parent.mkdir(parents=True, exist_ok=True)
    return path

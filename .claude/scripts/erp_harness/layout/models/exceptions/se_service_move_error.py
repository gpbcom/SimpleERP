from __future__ import annotations


class SEServiceMoveError(Exception):
    """Raised when a service folder cannot be moved: its target ``backend/<name>`` already exists."""

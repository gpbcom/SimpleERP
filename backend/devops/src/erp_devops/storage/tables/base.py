from __future__ import annotations

# Third-party imports
from sqlalchemy.orm import DeclarativeBase


class TableBase(DeclarativeBase):
    """The declarative base of every table of the DevOps schema.

    Notes:
        - A table subclasses this class, so that all of them share one ``metadata``.
    """

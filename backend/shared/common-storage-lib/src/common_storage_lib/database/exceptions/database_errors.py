from __future__ import annotations


class SEDatabaseError(Exception):
    """Base class for every error raised while using the PostgreSQL database."""


class SEDatabaseMigrationError(SEDatabaseError):
    """Raised when the schema migrations cannot be applied."""


class SEDatabaseNotAnsweringError(SEDatabaseError):
    """Raised when the database server cannot be reached or does not answer in time."""


class SEDatabaseNotOpenError(SEDatabaseError):
    """Raised when the database is used before it is opened or after it is closed."""


class SEDatabaseRefusedError(SEDatabaseError):
    """Raised when the database server refuses a statement."""


class SEDatabaseSettingsError(SEDatabaseError):
    """Raised when the database settings or a database URL cannot be read or are refused."""

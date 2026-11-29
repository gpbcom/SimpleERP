from __future__ import annotations


class SEPostgresTestServerError(Exception):
    """Base class for every error raised while running the PostgreSQL test server."""


class SEPostgresBinariesNotFoundError(SEPostgresTestServerError):
    """Raised when no PostgreSQL server binaries are found in the search folders."""


class SEPostgresTestServerNotStartedError(SEPostgresTestServerError):
    """Raised when the PostgreSQL test server is used before it is started."""


class SEPostgresTestServerStartFailedError(SEPostgresTestServerError):
    """Raised when the PostgreSQL test server does not start in time."""

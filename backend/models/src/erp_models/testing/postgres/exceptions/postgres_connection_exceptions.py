from __future__ import annotations


class SEInvalidPostgresConnectionException(Exception):
    """Exception raised when an invalid PostgresConnection is provided."""


class SEPostgresConnectionInvalidDatabase(SEInvalidPostgresConnectionException):
    """Exception raised when an invalid ``database`` is provided."""


class SEPostgresConnectionInvalidHost(SEInvalidPostgresConnectionException):
    """Exception raised when an invalid ``host`` is provided."""


class SEPostgresConnectionInvalidPort(SEInvalidPostgresConnectionException):
    """Exception raised when an invalid ``port`` is provided."""


class SEPostgresConnectionInvalidUser(SEInvalidPostgresConnectionException):
    """Exception raised when an invalid ``user`` is provided."""

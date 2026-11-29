from __future__ import annotations


class SEInvalidPostgresServerConfigException(Exception):
    """Exception raised when an invalid PostgresServerConfig is provided."""


class SEPostgresServerConfigInvalidDatabase(SEInvalidPostgresServerConfigException):
    """Exception raised when an invalid ``database`` is provided."""


class SEPostgresServerConfigInvalidSearchDirs(SEInvalidPostgresServerConfigException):
    """Exception raised when an invalid ``search_dirs`` is provided."""


class SEPostgresServerConfigInvalidStartTimeoutS(SEInvalidPostgresServerConfigException):
    """Exception raised when an invalid ``start_timeout_s`` is provided."""


class SEPostgresServerConfigInvalidUser(SEInvalidPostgresServerConfigException):
    """Exception raised when an invalid ``user`` is provided."""

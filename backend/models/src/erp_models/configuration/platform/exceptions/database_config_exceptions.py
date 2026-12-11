from __future__ import annotations


class SEInvalidDatabaseConfigException(Exception):
    """Exception raised when an invalid DatabaseConfig is provided.

    Notes:
        It subclasses ``Exception`` and not ``ValueError``, so that Pydantic does not wrap it in a
        ``ValidationError``.
    """


class SEDatabaseConfigInvalidConnectTimeoutS(SEInvalidDatabaseConfigException):
    """Exception raised when an invalid ``connect_timeout_s`` is provided."""


class SEDatabaseConfigInvalidHost(SEInvalidDatabaseConfigException):
    """Exception raised when an invalid ``host`` is provided."""


class SEDatabaseConfigInvalidLoaderUser(SEInvalidDatabaseConfigException):
    """Exception raised when an invalid ``loader_user`` is provided."""


class SEDatabaseConfigInvalidName(SEInvalidDatabaseConfigException):
    """Exception raised when an invalid ``name`` is provided."""


class SEDatabaseConfigInvalidOwnerPasswordKey(SEInvalidDatabaseConfigException):
    """Exception raised when an invalid ``owner_password_key`` is provided."""


class SEDatabaseConfigInvalidOwnerUser(SEInvalidDatabaseConfigException):
    """Exception raised when an invalid ``owner_user`` is provided."""


class SEDatabaseConfigInvalidPoolSize(SEInvalidDatabaseConfigException):
    """Exception raised when an invalid ``pool_size`` is provided."""


class SEDatabaseConfigInvalidPoolTimeoutS(SEInvalidDatabaseConfigException):
    """Exception raised when an invalid ``pool_timeout_s`` is provided."""


class SEDatabaseConfigInvalidPort(SEInvalidDatabaseConfigException):
    """Exception raised when an invalid ``port`` is provided."""


class SEDatabaseConfigInvalidServicePasswordKey(SEInvalidDatabaseConfigException):
    """Exception raised when an invalid ``service_password_key`` is provided."""


class SEDatabaseConfigInvalidServiceUser(SEInvalidDatabaseConfigException):
    """Exception raised when an invalid ``service_user`` is provided."""

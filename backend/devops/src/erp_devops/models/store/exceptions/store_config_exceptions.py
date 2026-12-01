from __future__ import annotations


class SEInvalidStoreConfigException(Exception):
    """Exception raised when an invalid StoreConfig is provided.

    Notes:
        It subclasses ``Exception`` and not ``ValueError``, so that Pydantic does not wrap it in a
        ``ValidationError``.
    """


class SEStoreConfigInvalidAuditPath(SEInvalidStoreConfigException):
    """Exception raised when an invalid ``audit_path`` is provided."""


class SEStoreConfigInvalidRightsPath(SEInvalidStoreConfigException):
    """Exception raised when an invalid ``rights_path`` is provided."""


class SEStoreConfigInvalidRunsPath(SEInvalidStoreConfigException):
    """Exception raised when an invalid ``runs_path`` is provided."""

from __future__ import annotations

from erp_models.exceptions import SEInvalidModelException


class SEInvalidErrorCatalogException(SEInvalidModelException):
    """Exception raised when an invalid ErrorCatalog is provided.

    Notes:
        It does not subclass ``ValueError``, so that Pydantic does not wrap it in a ``ValidationError``.
    """


class SEErrorCatalogInvalidCodes(SEInvalidErrorCatalogException):
    """Exception raised when an invalid ``codes`` is provided."""


class SEErrorCatalogUnknownCode(SEInvalidErrorCatalogException):
    """Exception raised when a code is not in the error catalogue."""


class SEErrorCatalogUnreadable(SEInvalidErrorCatalogException):
    """Exception raised when the error catalogue file cannot be read."""

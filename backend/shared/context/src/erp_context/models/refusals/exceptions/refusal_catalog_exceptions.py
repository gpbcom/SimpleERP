from __future__ import annotations

from erp_models.exceptions import SEInvalidModelException


class SEInvalidRefusalCatalogException(SEInvalidModelException):
    """Exception raised when an invalid RefusalCatalog is provided.

    Notes:
        It does not subclass ``ValueError``, so that Pydantic does not wrap it in a ``ValidationError``.
    """


class SERefusalCatalogInvalidEntries(SEInvalidRefusalCatalogException):
    """Exception raised when an invalid ``entries`` is provided."""


class SERefusalCatalogUnreadable(SEInvalidRefusalCatalogException):
    """Exception raised when the refusal catalogue file cannot be read."""

from __future__ import annotations


class SEInvalidSecurityTermCatalogException(Exception):
    """Exception raised when an invalid SecurityTermCatalog is provided.

    Notes:
        It subclasses ``Exception`` and not ``ValueError``, so that Pydantic does not wrap it in a
        ``ValidationError``.
    """

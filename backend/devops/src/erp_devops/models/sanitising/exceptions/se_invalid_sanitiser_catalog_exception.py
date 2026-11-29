from __future__ import annotations


class SEInvalidSanitiserCatalogException(Exception):
    """Exception raised when an invalid SanitiserCatalog is provided.

    Notes:
        It subclasses ``Exception`` and not ``ValueError``, so that Pydantic does not wrap it in a
        ``ValidationError``.
    """

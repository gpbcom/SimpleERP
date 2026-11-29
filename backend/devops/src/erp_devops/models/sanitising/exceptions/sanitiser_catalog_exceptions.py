from __future__ import annotations


class SEInvalidSanitiserCatalogException(Exception):
    """Exception raised when an invalid SanitiserCatalog is provided.

    Notes:
        It subclasses ``Exception`` and not ``ValueError``, so that Pydantic does not wrap it in a
        ``ValidationError``.
    """


class SESanitiserCatalogInvalidPatterns(SEInvalidSanitiserCatalogException):
    """Exception raised when an invalid ``patterns`` is provided."""


class SESanitiserCatalogInvalidReplacement(SEInvalidSanitiserCatalogException):
    """Exception raised when an invalid ``replacement`` is provided."""


class SESanitiserCatalogUnreadable(SEInvalidSanitiserCatalogException):
    """Exception raised when the SanitiserCatalog file cannot be read."""

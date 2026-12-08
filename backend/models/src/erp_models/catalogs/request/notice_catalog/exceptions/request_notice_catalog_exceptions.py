from __future__ import annotations


class SEInvalidRequestNoticeCatalogException(Exception):
    """Exception raised when an invalid RequestNoticeCatalog is provided.

    Notes:
        It subclasses ``Exception`` and not ``ValueError``, so that Pydantic does not wrap it in a
        ``ValidationError``.
    """


class SERequestNoticeCatalogInvalidAiDisclosure(SEInvalidRequestNoticeCatalogException):
    """Exception raised when an invalid ``ai_disclosure`` is provided."""


class SERequestNoticeCatalogInvalidTexts(SEInvalidRequestNoticeCatalogException):
    """Exception raised when an invalid ``texts`` is provided."""


class SERequestNoticeCatalogUnreadable(SEInvalidRequestNoticeCatalogException):
    """Exception raised when the RequestNoticeCatalog file cannot be read."""

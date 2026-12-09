from __future__ import annotations


class SEInvalidAssistantToolCatalogException(Exception):
    """Exception raised when an invalid AssistantToolCatalog is provided.

    Notes:
        It subclasses ``Exception`` and not ``ValueError``, so that Pydantic does not wrap it in a
        ``ValidationError``.
    """


class SEAssistantToolCatalogInvalidExcluded(SEInvalidAssistantToolCatalogException):
    """Exception raised when an invalid ``excluded`` is provided."""


class SEAssistantToolCatalogInvalidTools(SEInvalidAssistantToolCatalogException):
    """Exception raised when an invalid ``tools`` is provided."""


class SEAssistantToolCatalogUnreadable(SEInvalidAssistantToolCatalogException):
    """Exception raised when the AssistantToolCatalog file cannot be read."""

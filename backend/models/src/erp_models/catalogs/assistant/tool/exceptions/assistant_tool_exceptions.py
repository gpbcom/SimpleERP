from __future__ import annotations


class SEInvalidAssistantToolException(Exception):
    """Exception raised when an invalid AssistantTool is provided.

    Notes:
        It subclasses ``Exception`` and not ``ValueError``, so that Pydantic does not wrap it in a
        ``ValidationError``.
    """


class SEAssistantToolInvalidEffect(SEInvalidAssistantToolException):
    """Exception raised when an invalid ``effect`` is provided."""


class SEAssistantToolInvalidMethod(SEInvalidAssistantToolException):
    """Exception raised when an invalid ``method`` is provided."""


class SEAssistantToolInvalidName(SEInvalidAssistantToolException):
    """Exception raised when an invalid ``name`` is provided."""


class SEAssistantToolInvalidPath(SEInvalidAssistantToolException):
    """Exception raised when an invalid ``path`` is provided."""


class SEAssistantToolInvalidRoles(SEInvalidAssistantToolException):
    """Exception raised when an invalid ``roles`` is provided."""

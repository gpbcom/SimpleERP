from __future__ import annotations


class SEInvalidAssistantToolOutcomeException(Exception):
    """Exception raised when an invalid AssistantToolOutcome is provided.

    Notes:
        It subclasses ``Exception`` and not ``ValueError``, so that Pydantic does not wrap it in a
        ``ValidationError``.
    """


class SEAssistantToolOutcomeInvalidContent(SEInvalidAssistantToolOutcomeException):
    """Exception raised when an invalid ``content`` is provided."""


class SEAssistantToolOutcomeInvalidHttpStatus(SEInvalidAssistantToolOutcomeException):
    """Exception raised when an invalid ``http_status`` is provided."""


class SEAssistantToolOutcomeInvalidMessage(SEInvalidAssistantToolOutcomeException):
    """Exception raised when an invalid ``message`` is provided."""


class SEAssistantToolOutcomeInvalidStatus(SEInvalidAssistantToolOutcomeException):
    """Exception raised when an invalid ``status`` is provided."""


class SEAssistantToolOutcomeInvalidTool(SEInvalidAssistantToolOutcomeException):
    """Exception raised when an invalid ``tool`` is provided."""

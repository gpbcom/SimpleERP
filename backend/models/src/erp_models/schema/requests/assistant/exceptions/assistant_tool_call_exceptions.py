from __future__ import annotations


class SEInvalidAssistantToolCallException(Exception):
    """Exception raised when an invalid AssistantToolCall is provided.

    Notes:
        It subclasses ``Exception`` and not ``ValueError``, so that Pydantic does not wrap it in a
        ``ValidationError``.
    """


class SEAssistantToolCallInvalidArguments(SEInvalidAssistantToolCallException):
    """Exception raised when an invalid ``arguments`` is provided."""


class SEAssistantToolCallInvalidCompany(SEInvalidAssistantToolCallException):
    """Exception raised when an invalid ``company`` is provided."""


class SEAssistantToolCallInvalidConfirmed(SEInvalidAssistantToolCallException):
    """Exception raised when an invalid ``confirmed`` is provided."""


class SEAssistantToolCallInvalidRole(SEInvalidAssistantToolCallException):
    """Exception raised when an invalid ``role`` is provided."""


class SEAssistantToolCallInvalidTool(SEInvalidAssistantToolCallException):
    """Exception raised when an invalid ``tool`` is provided."""

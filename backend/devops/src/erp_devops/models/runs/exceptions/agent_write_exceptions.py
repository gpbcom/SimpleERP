from __future__ import annotations


class SEInvalidAgentWriteException(Exception):
    """Exception raised when an invalid AgentWrite is provided.

    Notes:
        It subclasses ``Exception`` and not ``ValueError``, so that Pydantic does not wrap it in a
        ``ValidationError``.
    """


class SEAgentWriteInvalidKind(SEInvalidAgentWriteException):
    """Exception raised when an invalid ``kind`` is provided."""


class SEAgentWriteInvalidReference(SEInvalidAgentWriteException):
    """Exception raised when an invalid ``reference`` is provided."""

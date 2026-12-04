from __future__ import annotations


class SEInvalidDevOpsAgentWriteException(Exception):
    """Exception raised when an invalid DevOpsAgentWrite is provided.

    Notes:
        It subclasses ``Exception`` and not ``ValueError``, so that Pydantic does not wrap it in a
        ``ValidationError``.
    """


class SEDevOpsAgentWriteInvalidKind(SEInvalidDevOpsAgentWriteException):
    """Exception raised when an invalid ``kind`` is provided."""


class SEDevOpsAgentWriteInvalidReference(SEInvalidDevOpsAgentWriteException):
    """Exception raised when an invalid ``reference`` is provided."""

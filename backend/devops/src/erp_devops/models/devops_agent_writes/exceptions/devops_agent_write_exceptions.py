from __future__ import annotations


class SEInvalidDevopsAgentWriteException(Exception):
    """Exception raised when an invalid DevopsAgentWrite is provided.

    Notes:
        It subclasses ``Exception`` and not ``ValueError``, so that Pydantic does not wrap it in a
        ``ValidationError``.
    """


class SEDevopsAgentWriteInvalidKind(SEInvalidDevopsAgentWriteException):
    """Exception raised when an invalid ``kind`` is provided."""


class SEDevopsAgentWriteInvalidReference(SEInvalidDevopsAgentWriteException):
    """Exception raised when an invalid ``reference`` is provided."""

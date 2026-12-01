from __future__ import annotations


class SEInvalidAgentRightException(Exception):
    """Exception raised when an invalid AgentRight is provided.

    Notes:
        It subclasses ``Exception`` and not ``ValueError``, so that Pydantic does not wrap it in a
        ``ValidationError``.
    """


class SEAgentRightInvalidChangedAt(SEInvalidAgentRightException):
    """Exception raised when an invalid ``changed_at`` is provided."""


class SEAgentRightInvalidChangedBy(SEInvalidAgentRightException):
    """Exception raised when an invalid ``changed_by`` is provided."""


class SEAgentRightInvalidGranted(SEInvalidAgentRightException):
    """Exception raised when an invalid ``granted`` is provided."""


class SEAgentRightInvalidPermission(SEInvalidAgentRightException):
    """Exception raised when an invalid ``permission`` is provided."""


class SEAgentRightInvalidRepository(SEInvalidAgentRightException):
    """Exception raised when an invalid ``repository`` is provided."""

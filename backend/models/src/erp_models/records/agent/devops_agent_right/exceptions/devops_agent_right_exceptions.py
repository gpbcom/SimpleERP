from __future__ import annotations


class SEInvalidDevOpsAgentRightException(Exception):
    """Exception raised when an invalid DevOpsAgentRight is provided.

    Notes:
        It subclasses ``Exception`` and not ``ValueError``, so that Pydantic does not wrap it in a
        ``ValidationError``.
    """


class SEDevOpsAgentRightInvalidChangedAt(SEInvalidDevOpsAgentRightException):
    """Exception raised when an invalid ``changed_at`` is provided."""


class SEDevOpsAgentRightInvalidChangedBy(SEInvalidDevOpsAgentRightException):
    """Exception raised when an invalid ``changed_by`` is provided."""


class SEDevOpsAgentRightInvalidGranted(SEInvalidDevOpsAgentRightException):
    """Exception raised when an invalid ``granted`` is provided."""


class SEDevOpsAgentRightInvalidPermission(SEInvalidDevOpsAgentRightException):
    """Exception raised when an invalid ``permission`` is provided."""


class SEDevOpsAgentRightInvalidRepository(SEInvalidDevOpsAgentRightException):
    """Exception raised when an invalid ``repository`` is provided."""

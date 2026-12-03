from __future__ import annotations


class SEInvalidDevopsAgentRightException(Exception):
    """Exception raised when an invalid DevopsAgentRight is provided.

    Notes:
        It subclasses ``Exception`` and not ``ValueError``, so that Pydantic does not wrap it in a
        ``ValidationError``.
    """


class SEDevopsAgentRightInvalidChangedAt(SEInvalidDevopsAgentRightException):
    """Exception raised when an invalid ``changed_at`` is provided."""


class SEDevopsAgentRightInvalidChangedBy(SEInvalidDevopsAgentRightException):
    """Exception raised when an invalid ``changed_by`` is provided."""


class SEDevopsAgentRightInvalidGranted(SEInvalidDevopsAgentRightException):
    """Exception raised when an invalid ``granted`` is provided."""


class SEDevopsAgentRightInvalidPermission(SEInvalidDevopsAgentRightException):
    """Exception raised when an invalid ``permission`` is provided."""


class SEDevopsAgentRightInvalidRepository(SEInvalidDevopsAgentRightException):
    """Exception raised when an invalid ``repository`` is provided."""

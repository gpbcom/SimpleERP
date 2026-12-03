from __future__ import annotations


class SEInvalidDevopsAgentReadException(Exception):
    """Exception raised when an invalid DevopsAgentRead is provided.

    Notes:
        It subclasses ``Exception`` and not ``ValueError``, so that Pydantic does not wrap it in a
        ``ValidationError``.
    """


class SEDevopsAgentReadInvalidCustomerRef(SEInvalidDevopsAgentReadException):
    """Exception raised when an invalid ``customer_ref`` is provided."""


class SEDevopsAgentReadInvalidReference(SEInvalidDevopsAgentReadException):
    """Exception raised when an invalid ``reference`` is provided."""


class SEDevopsAgentReadInvalidTarget(SEInvalidDevopsAgentReadException):
    """Exception raised when an invalid ``target`` is provided."""

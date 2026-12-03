from __future__ import annotations


class SEInvalidPageFilterException(Exception):
    """Exception raised when an invalid PageFilter is provided.

    Notes:
        It subclasses ``Exception`` and not ``ValueError``, so that Pydantic does not wrap it in a
        ``ValidationError``, and the problem handler answers it as an invalid request.
    """


class SEInvalidIssueFilterException(SEInvalidPageFilterException):
    """Exception raised when an invalid IssueFilter is provided."""


class SEInvalidRequestFilterException(SEInvalidPageFilterException):
    """Exception raised when an invalid RequestFilter is provided."""


class SEIssueFilterInvalidState(SEInvalidIssueFilterException):
    """Exception raised when an invalid ``state`` is provided."""


class SEPageFilterInvalidCursor(SEInvalidPageFilterException):
    """Exception raised when an invalid ``cursor`` is provided."""


class SEPageFilterInvalidLimit(SEInvalidPageFilterException):
    """Exception raised when an invalid ``limit`` is provided."""


class SEPageFilterInvalidView(SEInvalidPageFilterException):
    """Exception raised when an invalid ``view`` is provided."""


class SERequestFilterInvalidCompany(SEInvalidRequestFilterException):
    """Exception raised when an invalid ``company`` is provided."""


class SERequestFilterInvalidKind(SEInvalidRequestFilterException):
    """Exception raised when an invalid ``kind`` is provided."""


class SERequestFilterInvalidState(SEInvalidRequestFilterException):
    """Exception raised when an invalid ``state`` is provided."""

from __future__ import annotations


class SEInvalidRequestVoteQueryException(Exception):
    """Exception raised when an invalid RequestVoteQuery is provided.

    Notes:
        It subclasses ``Exception`` and not ``ValueError``, so that Pydantic does not wrap it in a
        ``ValidationError``.
    """


class SERequestVoteQueryInvalidCompany(SEInvalidRequestVoteQueryException):
    """Exception raised when an invalid ``company`` is provided."""


class SERequestVoteQueryInvalidCursor(SEInvalidRequestVoteQueryException):
    """Exception raised when an invalid ``cursor`` is provided."""


class SERequestVoteQueryInvalidLimit(SEInvalidRequestVoteQueryException):
    """Exception raised when an invalid ``limit`` is provided."""


class SERequestVoteQueryInvalidRequest(SEInvalidRequestVoteQueryException):
    """Exception raised when an invalid ``request`` is provided."""


class SERequestVoteQueryInvalidState(SEInvalidRequestVoteQueryException):
    """Exception raised when an invalid ``state`` is provided."""


class SERequestVoteQueryInvalidView(SEInvalidRequestVoteQueryException):
    """Exception raised when an invalid ``view`` is provided."""


class SERequestVoteQueryInvalidVoter(SEInvalidRequestVoteQueryException):
    """Exception raised when an invalid ``voter`` is provided."""

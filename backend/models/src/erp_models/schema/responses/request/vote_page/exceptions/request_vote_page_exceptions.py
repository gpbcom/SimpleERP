from __future__ import annotations


class SEInvalidRequestVotePageException(Exception):
    """Exception raised when an invalid RequestVotePage is provided.

    Notes:
        It subclasses ``Exception`` and not ``ValueError``, so that Pydantic does not wrap it in a
        ``ValidationError``.
    """


class SERequestVotePageInvalidNewThisMonth(SEInvalidRequestVotePageException):
    """Exception raised when an invalid ``new_this_month`` is provided."""

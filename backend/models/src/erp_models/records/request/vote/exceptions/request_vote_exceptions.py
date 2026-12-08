from __future__ import annotations


class SEInvalidRequestVoteException(Exception):
    """Exception raised when an invalid RequestVote is provided.

    Notes:
        It subclasses ``Exception`` and not ``ValueError``, so that Pydantic does not wrap it in a
        ``ValidationError``.
    """


class SERequestVoteInvalidCompany(SEInvalidRequestVoteException):
    """Exception raised when an invalid ``company`` is provided."""


class SERequestVoteInvalidRequest(SEInvalidRequestVoteException):
    """Exception raised when an invalid ``request`` is provided."""


class SERequestVoteInvalidState(SEInvalidRequestVoteException):
    """Exception raised when an invalid ``state`` is provided."""


class SERequestVoteInvalidVotedAt(SEInvalidRequestVoteException):
    """Exception raised when an invalid ``voted_at`` is provided."""

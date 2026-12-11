from __future__ import annotations


class SEInvalidRequestVoteTallyException(Exception):
    """Exception raised when an invalid RequestVoteTally is provided.

    Notes:
        It subclasses ``Exception`` and not ``ValueError``, so that Pydantic does not wrap it in a
        ``ValidationError``.
    """


class SERequestVoteTallyInvalidRequest(SEInvalidRequestVoteTallyException):
    """Exception raised when an invalid ``request`` is provided."""


class SERequestVoteTallyInvalidVoted(SEInvalidRequestVoteTallyException):
    """Exception raised when an invalid ``voted`` is provided."""


class SERequestVoteTallyInvalidVotes(SEInvalidRequestVoteTallyException):
    """Exception raised when an invalid ``votes`` is provided."""

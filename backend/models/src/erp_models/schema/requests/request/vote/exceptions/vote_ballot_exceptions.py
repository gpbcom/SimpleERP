from __future__ import annotations


class SEInvalidVoteBallotException(Exception):
    """Exception raised when an invalid VoteBallot is provided.

    Notes:
        It subclasses ``Exception`` and not ``ValueError``, so that Pydantic does not wrap it in a
        ``ValidationError``.
    """


class SEVoteBallotInvalidRequestId(SEInvalidVoteBallotException):
    """Exception raised when an invalid ``request_id`` is provided."""

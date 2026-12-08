from __future__ import annotations


class SEInvalidVoteCastingException(Exception):
    """Exception raised when an invalid VoteCasting is provided.

    Notes:
        It subclasses ``Exception`` and not ``ValueError``, so that Pydantic does not wrap it in a
        ``ValidationError``.
    """


class SEVoteCastingInvalidCompany(SEInvalidVoteCastingException):
    """Exception raised when an invalid ``company`` is provided."""


class SEVoteCastingInvalidRequest(SEInvalidVoteCastingException):
    """Exception raised when an invalid ``request`` is provided."""

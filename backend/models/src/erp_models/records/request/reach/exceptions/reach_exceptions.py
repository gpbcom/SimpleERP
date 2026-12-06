from __future__ import annotations


class SEInvalidReachException(Exception):
    """Exception raised when an invalid Reach is provided.

    Notes:
        It subclasses ``Exception`` and not ``ValueError``, so that Pydantic does not wrap it in a
        ``ValidationError``.
    """


class SEReachInvalidCompanies(SEInvalidReachException):
    """Exception raised when an invalid ``companies`` is provided."""


class SEReachInvalidUsers(SEInvalidReachException):
    """Exception raised when an invalid ``users`` is provided."""


class SEReachInvalidVotes(SEInvalidReachException):
    """Exception raised when an invalid ``votes`` is provided."""

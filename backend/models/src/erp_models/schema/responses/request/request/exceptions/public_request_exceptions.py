from __future__ import annotations


class SEInvalidPublicRequestException(Exception):
    """Exception raised when an invalid PublicRequest is provided.

    Notes:
        It subclasses ``Exception`` and not ``ValueError``, so that Pydantic does not wrap it in a
        ``ValidationError``.
    """


class SEPublicRequestInvalidDeclinedAt(SEInvalidPublicRequestException):
    """Exception raised when an invalid ``declined_at`` is provided."""


class SEPublicRequestInvalidReason(SEInvalidPublicRequestException):
    """Exception raised when an invalid ``reason`` is provided."""


class SEPublicRequestInvalidRequest(SEInvalidPublicRequestException):
    """Exception raised when an invalid ``request`` is provided."""


class SEPublicRequestInvalidTitle(SEInvalidPublicRequestException):
    """Exception raised when an invalid ``title`` is provided."""


class SEPublicRequestInvalidVoted(SEInvalidPublicRequestException):
    """Exception raised when an invalid ``voted`` is provided."""


class SEPublicRequestInvalidVotes(SEInvalidPublicRequestException):
    """Exception raised when an invalid ``votes`` is provided."""

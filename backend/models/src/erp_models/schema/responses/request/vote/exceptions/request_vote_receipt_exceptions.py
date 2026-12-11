from __future__ import annotations


class SEInvalidRequestVoteReceiptException(Exception):
    """Exception raised when an invalid RequestVoteReceipt is provided.

    Notes:
        It subclasses ``Exception`` and not ``ValueError``, so that Pydantic does not wrap it in a
        ``ValidationError``.
    """


class SERequestVoteReceiptInvalidRequestId(SEInvalidRequestVoteReceiptException):
    """Exception raised when an invalid ``request_id`` is provided."""


class SERequestVoteReceiptInvalidState(SEInvalidRequestVoteReceiptException):
    """Exception raised when an invalid ``state`` is provided."""


class SERequestVoteReceiptInvalidVotedAt(SEInvalidRequestVoteReceiptException):
    """Exception raised when an invalid ``voted_at`` is provided."""

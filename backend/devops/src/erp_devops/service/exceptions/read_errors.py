from __future__ import annotations


class SEReadError(Exception):
    """Base class for every error raised while reading a list or a USER ticket.

    Notes:
        This family is shared by several entities, and mirrors the one of ``service.reads.exceptions`` until it goes.
    """


class SEReadInvalidCursorError(SEReadError):
    """Raised when the cursor is not one the service gave."""


class SEReadInvalidLimitError(SEReadError):
    """Raised when the limit is not between 1 and the server page size."""


class SEReadInvalidViewError(SEReadError):
    """Raised when the view asked for is not one the list names."""


class SEReadNoViewError(SEReadError):
    """Raised when a list names no saved view."""


class SEReadNotFoundError(SEReadError):
    """Raised when the request, the draft or the ticket asked for does not exist."""


class SEReadSourceNotAnsweringError(SEReadError):
    """Raised when GitHub cannot be reached, times out or is overloaded."""


class SEReadSourceRefusedError(SEReadError):
    """Raised when GitHub refuses a read, which no retry can change."""

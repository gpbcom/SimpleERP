from __future__ import annotations


class SEProblemError(Exception):
    """Base class for every error raised while building a problem body."""


class SEProblemUnknownCodeError(SEProblemError):
    """Raised when a problem is asked for a code that is not in the error catalogue."""

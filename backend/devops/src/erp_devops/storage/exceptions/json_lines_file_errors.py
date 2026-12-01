from __future__ import annotations


class SEJsonLinesFileError(Exception):
    """Base class for every error raised while reading or appending to a JSON-lines file."""


class SEJsonLinesFileUnreadableError(SEJsonLinesFileError):
    """Raised when a JSON-lines file cannot be read."""


class SEJsonLinesFileUnwritableError(SEJsonLinesFileError):
    """Raised when a line cannot be appended to a JSON-lines file."""

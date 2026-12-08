from __future__ import annotations


class SERequestVoteStorageError(Exception):
    """Base class for every error raised while storing a request vote."""


class SERequestVoteRecordUnreadableError(SERequestVoteStorageError):
    """Raised when a stored line is not a valid request vote."""

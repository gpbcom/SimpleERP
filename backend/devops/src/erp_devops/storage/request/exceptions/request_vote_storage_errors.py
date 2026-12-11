from __future__ import annotations


class SERequestVoteStorageError(Exception):
    """Base class for every error raised while storing a request vote."""


class SERequestVoteAlreadyStoredError(SERequestVoteStorageError):
    """Raised when a vote is stored again for a request the voter already voted on."""


class SERequestVoteTicketMissingError(SERequestVoteStorageError):
    """Raised when a vote is stored for a ticket that does not exist."""

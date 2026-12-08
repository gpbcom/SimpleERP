from __future__ import annotations


class SERequestVoteError(Exception):
    """Base class for every error raised while voting on a declined request."""


class SERequestVoteDuplicateError(SERequestVoteError):
    """Raised when a company already has a counted vote on a request."""


class SERequestVoteNotFoundError(SERequestVoteError):
    """Raised when a company has no counted vote to withdraw."""


class SERequestVoteNotPublicError(SERequestVoteError):
    """Raised when a request is unknown or no longer declined, so it takes no vote."""

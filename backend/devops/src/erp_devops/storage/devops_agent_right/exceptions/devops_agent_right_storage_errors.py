from __future__ import annotations


class SEDevopsAgentRightStorageError(Exception):
    """Base class for every error raised while storing an agent right."""


class SEDevopsAgentRightRecordUnreadableError(SEDevopsAgentRightStorageError):
    """Raised when a stored line is not a valid agent right."""

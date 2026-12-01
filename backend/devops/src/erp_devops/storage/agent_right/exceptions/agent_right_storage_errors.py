from __future__ import annotations


class SEAgentRightStorageError(Exception):
    """Base class for every error raised while storing an agent right."""


class SEAgentRightRecordUnreadableError(SEAgentRightStorageError):
    """Raised when a stored line is not a valid agent right."""

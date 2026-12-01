from __future__ import annotations


class SEAgentRunStorageError(Exception):
    """Base class for every error raised while storing an agent run."""


class SEAgentRunAlreadyStoredError(SEAgentRunStorageError):
    """Raised when a run of the same run identifier is already stored."""


class SEAgentRunRecordUnreadableError(SEAgentRunStorageError):
    """Raised when a stored line is not a valid agent run."""

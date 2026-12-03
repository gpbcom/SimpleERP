from __future__ import annotations


class SEDevopsAgentRunStorageError(Exception):
    """Base class for every error raised while storing an agent run."""


class SEDevopsAgentRunAlreadyStoredError(SEDevopsAgentRunStorageError):
    """Raised when a run of the same run identifier is already stored."""


class SEDevopsAgentRunRecordUnreadableError(SEDevopsAgentRunStorageError):
    """Raised when a stored line is not a valid agent run."""

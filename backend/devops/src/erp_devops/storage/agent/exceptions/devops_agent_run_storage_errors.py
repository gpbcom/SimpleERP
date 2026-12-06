from __future__ import annotations


class SEDevOpsAgentRunStorageError(Exception):
    """Base class for every error raised while storing an agent run."""


class SEDevOpsAgentRunAlreadyStoredError(SEDevOpsAgentRunStorageError):
    """Raised when a run of the same run identifier is already stored."""


class SEDevOpsAgentRunRecordUnreadableError(SEDevOpsAgentRunStorageError):
    """Raised when a stored line is not a valid agent run."""

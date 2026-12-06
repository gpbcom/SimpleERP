from __future__ import annotations


class SEDevOpsAgentRightStorageError(Exception):
    """Base class for every error raised while storing an agent right."""


class SEDevOpsAgentRightRecordUnreadableError(SEDevOpsAgentRightStorageError):
    """Raised when a stored line is not a valid agent right."""

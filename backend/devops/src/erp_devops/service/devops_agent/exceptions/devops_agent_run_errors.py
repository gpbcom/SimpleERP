from __future__ import annotations


class SEDevOpsAgentRunError(Exception):
    """Base class for every error raised while recording or reading an agent run."""


class SEDevOpsAgentRunDuplicateError(SEDevOpsAgentRunError):
    """Raised when a run of the same run identifier is already recorded."""

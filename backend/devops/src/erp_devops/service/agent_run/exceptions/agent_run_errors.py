from __future__ import annotations


class SEAgentRunError(Exception):
    """Base class for every error raised while recording or reading an agent run."""


class SEAgentRunDuplicateError(SEAgentRunError):
    """Raised when a run of the same run identifier is already recorded."""

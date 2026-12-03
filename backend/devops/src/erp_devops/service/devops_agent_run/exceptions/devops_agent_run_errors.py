from __future__ import annotations


class SEDevopsAgentRunError(Exception):
    """Base class for every error raised while recording or reading an agent run."""


class SEDevopsAgentRunDuplicateError(SEDevopsAgentRunError):
    """Raised when a run of the same run identifier is already recorded."""

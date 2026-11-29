from __future__ import annotations


class SETriageError(Exception):
    """Base class for every error raised while triaging a request."""


class SETriageTransitionError(SETriageError):
    """Raised when a triage cannot move to the stage asked for."""

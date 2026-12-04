from __future__ import annotations


class SERequestTriageError(Exception):
    """Base class for every error raised while triaging a request."""


class SERequestTriageTransitionError(SERequestTriageError):
    """Raised when a triage cannot move to the stage asked for."""

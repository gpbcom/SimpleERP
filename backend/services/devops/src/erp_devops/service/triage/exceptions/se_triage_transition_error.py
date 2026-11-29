from __future__ import annotations

from erp_devops.service.triage.exceptions.se_triage_error import SETriageError


class SETriageTransitionError(SETriageError):
    """Raised when a triage cannot move to the stage asked for."""

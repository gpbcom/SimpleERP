from __future__ import annotations

from erp_devops.models.config.triage_targets.exceptions.triage_target.se_invalid_triage_target_exception import (
    SEInvalidTriageTargetException,
)


class SETriageTargetAmbiguousResolution(SEInvalidTriageTargetException):
    """Exception raised when a TriageTarget does not state exactly one resolution target."""

from __future__ import annotations

from erp_devops.models.config.triage_targets.exceptions.triage_target.se_invalid_triage_target_exception import (
    SEInvalidTriageTargetException,
)


class SETriageTargetAcknowledgeAfterResolve(SEInvalidTriageTargetException):
    """Exception raised when a TriageTarget acknowledges later than it resolves."""

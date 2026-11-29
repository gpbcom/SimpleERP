from __future__ import annotations

from erp_devops.models.config.triage_targets.exceptions.triage_target.se_invalid_triage_target_exception import (
    SEInvalidTriageTargetException,
)


class SETriageTargetInvalidResolveWithinH(SEInvalidTriageTargetException):
    """Exception raised when an invalid ``resolve_within_h`` is provided."""

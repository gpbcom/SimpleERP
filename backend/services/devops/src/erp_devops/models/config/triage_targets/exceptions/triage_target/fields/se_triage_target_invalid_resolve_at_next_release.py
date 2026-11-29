from __future__ import annotations

from erp_devops.models.config.triage_targets.exceptions.triage_target.se_invalid_triage_target_exception import (
    SEInvalidTriageTargetException,
)


class SETriageTargetInvalidResolveAtNextRelease(SEInvalidTriageTargetException):
    """Exception raised when an invalid ``resolve_at_next_release`` is provided."""

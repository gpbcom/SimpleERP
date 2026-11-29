from __future__ import annotations

from .se_invalid_triage_targets_config_exception import (
    SEInvalidTriageTargetsConfigException,
)


class SETriageTargetsConfigInvalidNormal(SEInvalidTriageTargetsConfigException):
    """Exception raised when an invalid ``normal`` is provided."""

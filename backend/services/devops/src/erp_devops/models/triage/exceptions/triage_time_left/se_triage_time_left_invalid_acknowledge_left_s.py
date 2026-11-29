from __future__ import annotations

# First-party imports
from erp_devops.models.triage.exceptions.triage_time_left.se_invalid_triage_time_left_exception import (
    SEInvalidTriageTimeLeftException,
)


class SETriageTimeLeftInvalidAcknowledgeLeftS(SEInvalidTriageTimeLeftException):
    """Exception raised when an invalid ``acknowledge_left_s`` is provided."""

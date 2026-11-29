from __future__ import annotations

# First-party imports
from erp_devops.models.triage.exceptions.triage.se_invalid_triage_exception import (
    SEInvalidTriageException,
)


class SETriageInvalidAcknowledgeBy(SEInvalidTriageException):
    """Exception raised when an invalid ``acknowledge_by`` is provided."""

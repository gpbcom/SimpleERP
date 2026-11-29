from __future__ import annotations

# First-party imports
from erp_devops.models.triage.exceptions.triage.se_invalid_triage_exception import (
    SEInvalidTriageException,
)


class SETriageAcknowledgeAfterResolve(SEInvalidTriageException):
    """Exception raised when ``acknowledge_by`` is after ``resolve_by``."""

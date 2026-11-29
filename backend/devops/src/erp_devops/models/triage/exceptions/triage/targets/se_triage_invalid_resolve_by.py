from __future__ import annotations

# First-party imports
from erp_devops.models.triage.exceptions.triage.se_invalid_triage_exception import (
    SEInvalidTriageException,
)


class SETriageInvalidResolveBy(SEInvalidTriageException):
    """Exception raised when an invalid ``resolve_by`` is provided."""

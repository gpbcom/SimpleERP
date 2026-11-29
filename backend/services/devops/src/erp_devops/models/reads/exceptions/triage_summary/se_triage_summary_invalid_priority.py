from __future__ import annotations

# First-party imports
from erp_devops.models.reads.exceptions.triage_summary.se_invalid_triage_summary_exception import (
    SEInvalidTriageSummaryException,
)


class SETriageSummaryInvalidPriority(SEInvalidTriageSummaryException):
    """Exception raised when an invalid ``priority`` is provided."""

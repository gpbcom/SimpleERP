from __future__ import annotations

# First-party imports
from erp_devops.models.reads.exceptions.read_issue.se_invalid_read_issue_exception import SEInvalidReadIssueException


class SEReadIssueInvalidUpdatedAt(SEInvalidReadIssueException):
    """Exception raised when an invalid ``updated_at`` is provided."""

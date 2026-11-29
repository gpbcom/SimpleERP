from __future__ import annotations

# First-party imports
from erp_devops.models.reads.exceptions.issue_filter.se_invalid_issue_filter_exception import (
    SEInvalidIssueFilterException,
)


class SEIssueFilterInvalidState(SEInvalidIssueFilterException):
    """Exception raised when an invalid ``state`` is provided."""

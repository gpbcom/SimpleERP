from __future__ import annotations

from erp_devops.models.intake.exceptions.intake_record.se_invalid_intake_record_exception import (
    SEInvalidIntakeRecordException,
)


class SEIntakeRecordInvalidSubIssueLinked(SEInvalidIntakeRecordException):
    """Exception raised when an invalid ``sub_issue_linked`` is provided."""

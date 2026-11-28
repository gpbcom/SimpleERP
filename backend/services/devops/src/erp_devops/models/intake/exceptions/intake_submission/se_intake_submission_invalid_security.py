from __future__ import annotations

from erp_devops.models.intake.exceptions.intake_submission.se_invalid_intake_submission_exception import (
    SEInvalidIntakeSubmissionException,
)


class SEIntakeSubmissionInvalidSecurity(SEInvalidIntakeSubmissionException):
    """Exception raised when an invalid ``security`` is provided."""

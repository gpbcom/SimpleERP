from __future__ import annotations

from erp_devops.models.intake.exceptions.intake_record.se_invalid_intake_record_exception import (
    SEInvalidIntakeRecordException,
)


class SEIntakeRecordInvalidFeatureNumber(SEInvalidIntakeRecordException):
    """Exception raised when an invalid ``feature_number`` is provided."""

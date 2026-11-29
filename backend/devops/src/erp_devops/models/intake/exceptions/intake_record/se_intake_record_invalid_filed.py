from __future__ import annotations

from erp_devops.models.intake.exceptions.intake_record.se_invalid_intake_record_exception import (
    SEInvalidIntakeRecordException,
)


class SEIntakeRecordInvalidFiled(SEInvalidIntakeRecordException):
    """Exception raised when an invalid ``filed`` is provided."""

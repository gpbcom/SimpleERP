from __future__ import annotations

from erp_devops.models.intake.exceptions.intake_record.se_invalid_intake_record_exception import (
    SEInvalidIntakeRecordException,
)


class SEIntakeRecordInvalidTicketNumber(SEInvalidIntakeRecordException):
    """Exception raised when an invalid ``ticket_number`` is provided."""

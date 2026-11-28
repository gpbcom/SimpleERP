from __future__ import annotations

from erp_devops.models.intake.exceptions.intake_receipt.se_invalid_intake_receipt_exception import (
    SEInvalidIntakeReceiptException,
)


class SEIntakeReceiptInvalidReference(SEInvalidIntakeReceiptException):
    """Exception raised when an invalid ``reference`` is provided."""

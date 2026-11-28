from __future__ import annotations

from erp_devops.storage.intake.exceptions.se_intake_record_storage_error import SEIntakeRecordStorageError


class SEIntakeRecordUnwritableError(SEIntakeRecordStorageError):
    """Raised when an intake record cannot be written to its folder."""

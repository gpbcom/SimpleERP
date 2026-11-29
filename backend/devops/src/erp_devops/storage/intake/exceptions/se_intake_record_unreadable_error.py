from __future__ import annotations

from erp_devops.storage.intake.exceptions.se_intake_record_storage_error import SEIntakeRecordStorageError


class SEIntakeRecordUnreadableError(SEIntakeRecordStorageError):
    """Raised when a stored intake record cannot be read or is not a valid record."""

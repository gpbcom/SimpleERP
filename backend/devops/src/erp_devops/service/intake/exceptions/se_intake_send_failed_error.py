from __future__ import annotations

from erp_devops.service.intake.exceptions.se_intake_error import SEIntakeError


class SEIntakeSendFailedError(SEIntakeError):
    """Raised when GitHub still does not answer after the last retry."""

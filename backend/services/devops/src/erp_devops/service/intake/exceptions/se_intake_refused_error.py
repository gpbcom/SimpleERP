from __future__ import annotations

from erp_devops.service.intake.exceptions.se_intake_error import SEIntakeError


class SEIntakeRefusedError(SEIntakeError):
    """Raised when GitHub refuses a call, which no retry can change."""

from __future__ import annotations


class SEIntakeError(Exception):
    """Base class for every error raised while filing a submission."""


class SEIntakeRefusedError(SEIntakeError):
    """Raised when GitHub refuses a call, which no retry can change."""


class SEIntakeSendFailedError(SEIntakeError):
    """Raised when GitHub still does not answer after the last retry."""

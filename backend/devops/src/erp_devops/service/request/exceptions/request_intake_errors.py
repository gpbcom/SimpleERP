from __future__ import annotations


class SERequestIntakeError(Exception):
    """Base class for every error raised while filing a submission."""


class SERequestIntakeRefusedError(SERequestIntakeError):
    """Raised when GitHub refuses a call, which no retry can change."""


class SERequestIntakeSendFailedError(SERequestIntakeError):
    """Raised when GitHub still does not answer after the last retry."""

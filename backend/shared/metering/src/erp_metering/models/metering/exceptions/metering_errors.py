from __future__ import annotations

from erp_models.exceptions import SEError


class SEMeteringError(SEError):
    """Base class for every error raised while metering a paid call."""


class SEMeteringBudgetExhaustedError(SEMeteringError):
    """Raised when a paid call without a legal duty meets an exhausted budget, before the call is made."""


class SEMeteringReservationRefusedError(SEMeteringError):
    """Raised when the metering server refuses a reservation."""


class SEMeteringServerUnavailableError(SEMeteringError):
    """Raised when the metering server cannot be reached or gives an answer the client cannot use."""


class SEMeteringUsageEventNotWrittenError(SEMeteringError):
    """Raised when a usage event cannot be written through the outbox."""

from __future__ import annotations

from erp_models.exceptions import SEInvalidModelException


class SEInvalidUsageEventException(SEInvalidModelException):
    """Exception raised when an invalid UsageEvent is provided.

    Notes:
        It subclasses ``Exception`` and not ``ValueError``, so that Pydantic does not wrap it in a
        ``ValidationError``.
    """


class SEUsageEventInvalidActualCost(SEInvalidUsageEventException):
    """Exception raised when an invalid ``actual_cost`` is provided."""


class SEUsageEventInvalidCall(SEInvalidUsageEventException):
    """Exception raised when an invalid ``call`` is provided."""


class SEUsageEventInvalidOverBudget(SEInvalidUsageEventException):
    """Exception raised when an invalid ``over_budget`` is provided."""


class SEUsageEventInvalidReservationId(SEInvalidUsageEventException):
    """Exception raised when an invalid ``reservation_id`` is provided."""


class SEUsageEventInvalidSettledAt(SEInvalidUsageEventException):
    """Exception raised when an invalid ``settled_at`` is provided."""

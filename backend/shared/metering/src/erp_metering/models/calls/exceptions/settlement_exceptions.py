from __future__ import annotations

from erp_models.exceptions import SEInvalidModelException


class SEInvalidSettlementException(SEInvalidModelException):
    """Exception raised when an invalid Settlement is provided.

    Notes:
        It subclasses ``Exception`` and not ``ValueError``, so that Pydantic does not wrap it in a
        ``ValidationError``.
    """


class SESettlementInvalidActualCost(SEInvalidSettlementException):
    """Exception raised when an invalid ``actual_cost`` is provided."""


class SESettlementInvalidReservationId(SEInvalidSettlementException):
    """Exception raised when an invalid ``reservation_id`` is provided."""

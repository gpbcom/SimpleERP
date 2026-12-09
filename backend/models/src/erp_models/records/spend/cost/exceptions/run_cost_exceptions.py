from __future__ import annotations


class SEInvalidRunCostException(Exception):
    """Exception raised when an invalid RunCost is provided.

    Notes:
        It subclasses ``Exception`` and not ``ValueError``, so that Pydantic does not wrap it in a
        ``ValidationError``.
    """


class SERunCostInvalidCostEur(SEInvalidRunCostException):
    """Exception raised when an invalid ``cost_eur`` is provided."""


class SERunCostInvalidKind(SEInvalidRunCostException):
    """Exception raised when an invalid ``kind`` is provided."""


class SERunCostInvalidRequestId(SEInvalidRunCostException):
    """Exception raised when an invalid ``request_id`` is provided."""


class SERunCostInvalidRunId(SEInvalidRunCostException):
    """Exception raised when an invalid ``run_id`` is provided."""


class SERunCostInvalidTurns(SEInvalidRunCostException):
    """Exception raised when an invalid ``turns`` is provided."""

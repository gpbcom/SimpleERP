from __future__ import annotations


class SEInvalidRunCostException(Exception):
    """Exception raised when an invalid RunCost is provided.

    Notes:
        It subclasses ``Exception`` and not ``ValueError``, so that Pydantic does not wrap it in a
        ``ValidationError``.
    """


class SERunCostInvalidCostEur(SEInvalidRunCostException):
    """Exception raised when an invalid ``cost_eur`` is provided."""


class SERunCostInvalidRequest(SEInvalidRunCostException):
    """Exception raised when an invalid ``request`` is provided."""


class SERunCostInvalidRunId(SEInvalidRunCostException):
    """Exception raised when an invalid ``run_id`` is provided."""


class SERunCostInvalidTurns(SEInvalidRunCostException):
    """Exception raised when an invalid ``turns`` is provided."""


class SERunCostInvalidWorkKind(SEInvalidRunCostException):
    """Exception raised when an invalid ``work_kind`` is provided."""

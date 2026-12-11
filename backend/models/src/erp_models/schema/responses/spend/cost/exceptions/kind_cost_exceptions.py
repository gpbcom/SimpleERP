from __future__ import annotations


class SEInvalidKindCostException(Exception):
    """Exception raised when an invalid KindCost is provided.

    Notes:
        It subclasses ``Exception`` and not ``ValueError``, so that Pydantic does not wrap it in a
        ``ValidationError``.
    """


class SEKindCostInvalidCostEur(SEInvalidKindCostException):
    """Exception raised when an invalid ``cost_eur`` is provided."""


class SEKindCostInvalidKind(SEInvalidKindCostException):
    """Exception raised when an invalid ``kind`` is provided."""


class SEKindCostInvalidRunCount(SEInvalidKindCostException):
    """Exception raised when an invalid ``run_count`` is provided."""

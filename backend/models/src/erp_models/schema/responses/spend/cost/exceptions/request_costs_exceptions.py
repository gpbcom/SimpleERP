from __future__ import annotations


class SEInvalidRequestCostsException(Exception):
    """Exception raised when an invalid RequestCosts is provided.

    Notes:
        It subclasses ``Exception`` and not ``ValueError``, so that Pydantic does not wrap it in a
        ``ValidationError``.
    """


class SERequestCostsInvalidKinds(SEInvalidRequestCostsException):
    """Exception raised when an invalid ``kinds`` is provided."""


class SERequestCostsInvalidRequestId(SEInvalidRequestCostsException):
    """Exception raised when an invalid ``request_id`` is provided."""


class SERequestCostsInvalidRuns(SEInvalidRequestCostsException):
    """Exception raised when an invalid ``runs`` is provided."""


class SERequestCostsInvalidTotalEur(SEInvalidRequestCostsException):
    """Exception raised when an invalid ``total_eur`` is provided."""


class SERequestCostsTotalMismatch(SEInvalidRequestCostsException):
    """Exception raised when ``total_eur`` differs from the sum of the costs of the runs."""

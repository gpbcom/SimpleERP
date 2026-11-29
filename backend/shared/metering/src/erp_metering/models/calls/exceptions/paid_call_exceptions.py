from __future__ import annotations

from erp_models.exceptions import SEInvalidModelException


class SEInvalidPaidCallException(SEInvalidModelException):
    """Exception raised when an invalid PaidCall is provided.

    Notes:
        It subclasses ``Exception`` and not ``ValueError``, so that Pydantic does not wrap it in a
        ``ValidationError``.
    """


class SEPaidCallInvalidCompanyId(SEInvalidPaidCallException):
    """Exception raised when an invalid ``company_id`` is provided."""


class SEPaidCallInvalidConnector(SEInvalidPaidCallException):
    """Exception raised when an invalid ``connector`` is provided."""


class SEPaidCallInvalidEstimatedCost(SEInvalidPaidCallException):
    """Exception raised when an invalid ``estimated_cost`` is provided."""


class SEPaidCallInvalidFeature(SEInvalidPaidCallException):
    """Exception raised when an invalid ``feature`` is provided."""


class SEPaidCallInvalidLegalDuty(SEInvalidPaidCallException):
    """Exception raised when an invalid ``legal_duty`` is provided."""


class SEPaidCallInvalidModule(SEInvalidPaidCallException):
    """Exception raised when an invalid ``module`` is provided."""


class SEPaidCallInvalidUserId(SEInvalidPaidCallException):
    """Exception raised when an invalid ``user_id`` is provided."""

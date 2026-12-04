from __future__ import annotations

from erp_models.exceptions import SEInvalidModelException


class SEInvalidProblemDetailsException(SEInvalidModelException):
    """Exception raised when an invalid ProblemDetails is provided.

    Notes:
        It does not subclass ``ValueError``, so that Pydantic does not wrap it in a ``ValidationError``.
    """


class SEProblemDetailsInvalidCode(SEInvalidProblemDetailsException):
    """Exception raised when an invalid ``code`` is provided."""


class SEProblemDetailsInvalidDetail(SEInvalidProblemDetailsException):
    """Exception raised when an invalid ``detail`` is provided."""


class SEProblemDetailsInvalidStatus(SEInvalidProblemDetailsException):
    """Exception raised when an invalid ``status`` is provided."""


class SEProblemDetailsInvalidTitle(SEInvalidProblemDetailsException):
    """Exception raised when an invalid ``title`` is provided."""

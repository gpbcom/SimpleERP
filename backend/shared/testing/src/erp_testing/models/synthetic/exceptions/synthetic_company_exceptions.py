from __future__ import annotations

from erp_models.exceptions import SEInvalidModelException


class SEInvalidSyntheticCompanyException(SEInvalidModelException):
    """Exception raised when an invalid SyntheticCompany is provided.

    Notes:
        It does not subclass ``ValueError``, so that Pydantic does not wrap it in a ``ValidationError``.
    """


class SESyntheticCompanyInvalidId(SEInvalidSyntheticCompanyException):
    """Exception raised when an invalid ``id`` is provided."""


class SESyntheticCompanyInvalidName(SEInvalidSyntheticCompanyException):
    """Exception raised when an invalid ``name`` is provided."""


class SESyntheticCompanyInvalidSector(SEInvalidSyntheticCompanyException):
    """Exception raised when an invalid ``sector`` is provided."""

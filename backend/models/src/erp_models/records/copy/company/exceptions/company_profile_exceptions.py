from __future__ import annotations


class SEInvalidCompanyProfileException(Exception):
    """Exception raised when an invalid CompanyProfile is provided.

    Notes:
        It subclasses ``Exception`` and not ``ValueError``, so that Pydantic does not wrap it in a
        ``ValidationError``.
    """


class SECompanyProfileInvalidCompanyId(SEInvalidCompanyProfileException):
    """Exception raised when an invalid ``company_id`` is provided."""


class SECompanyProfileInvalidCountry(SEInvalidCompanyProfileException):
    """Exception raised when an invalid ``country`` is provided."""


class SECompanyProfileInvalidSectors(SEInvalidCompanyProfileException):
    """Exception raised when an invalid ``sectors`` is provided."""

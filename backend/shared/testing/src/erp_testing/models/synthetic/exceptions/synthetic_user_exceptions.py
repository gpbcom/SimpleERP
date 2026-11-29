from __future__ import annotations

from erp_models.exceptions import SEInvalidModelException


class SEInvalidSyntheticUserException(SEInvalidModelException):
    """Exception raised when an invalid SyntheticUser is provided.

    Notes:
        It does not subclass ``ValueError``, so that Pydantic does not wrap it in a ``ValidationError``.
    """


class SESyntheticUserInvalidCompanyId(SEInvalidSyntheticUserException):
    """Exception raised when an invalid ``company_id`` is provided."""


class SESyntheticUserInvalidEmail(SEInvalidSyntheticUserException):
    """Exception raised when an invalid ``email`` is provided."""


class SESyntheticUserInvalidId(SEInvalidSyntheticUserException):
    """Exception raised when an invalid ``id`` is provided."""


class SESyntheticUserInvalidName(SEInvalidSyntheticUserException):
    """Exception raised when an invalid ``name`` is provided."""

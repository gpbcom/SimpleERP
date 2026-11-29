from __future__ import annotations

from erp_models.exceptions import SEInvalidModelException


class SEInvalidRefusalCodeException(SEInvalidModelException):
    """Exception raised when an invalid RefusalCode is provided.

    Notes:
        It does not subclass ``ValueError``, so that Pydantic does not wrap it in a ``ValidationError``.
    """


class SERefusalCodeInvalidActionKey(SEInvalidRefusalCodeException):
    """Exception raised when an invalid ``action_key`` is provided."""


class SERefusalCodeInvalidCode(SEInvalidRefusalCodeException):
    """Exception raised when an invalid ``code`` is provided."""


class SERefusalCodeInvalidReason(SEInvalidRefusalCodeException):
    """Exception raised when an invalid ``reason`` is provided."""


class SERefusalCodeInvalidReference(SEInvalidRefusalCodeException):
    """Exception raised when an invalid ``reference`` is provided."""


class SERefusalCodeInvalidStatus(SEInvalidRefusalCodeException):
    """Exception raised when an invalid ``status`` is provided."""


class SERefusalCodeInvalidTitleKey(SEInvalidRefusalCodeException):
    """Exception raised when an invalid ``title_key`` is provided."""


class SERefusalCodeInvalidWhyKey(SEInvalidRefusalCodeException):
    """Exception raised when an invalid ``why_key`` is provided."""

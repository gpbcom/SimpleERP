from __future__ import annotations

from erp_models.exceptions import SEInvalidModelException


class SEInvalidErrorCodeEntryException(SEInvalidModelException):
    """Exception raised when an invalid ErrorCodeEntry is provided.

    Notes:
        It does not subclass ``ValueError``, so that Pydantic does not wrap it in a ``ValidationError``.
    """


class SEErrorCodeEntryInvalidAction(SEInvalidErrorCodeEntryException):
    """Exception raised when an invalid ``action`` is provided."""


class SEErrorCodeEntryInvalidReference(SEInvalidErrorCodeEntryException):
    """Exception raised when an invalid ``reference`` is provided."""


class SEErrorCodeEntryInvalidTitle(SEInvalidErrorCodeEntryException):
    """Exception raised when an invalid ``title`` is provided."""


class SEErrorCodeEntryInvalidWhy(SEInvalidErrorCodeEntryException):
    """Exception raised when an invalid ``why`` is provided."""

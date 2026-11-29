from __future__ import annotations

from erp_models.exceptions import SEInvalidModelException


class SEInvalidContractChangeException(SEInvalidModelException):
    """Exception raised when an invalid ContractChange is provided.

    Notes:
        It does not subclass ``ValueError``, so that Pydantic does not wrap it in a ``ValidationError``.
    """


class SEContractChangeInvalidKind(SEInvalidContractChangeException):
    """Exception raised when an invalid ``kind`` is provided."""


class SEContractChangeInvalidLocation(SEInvalidContractChangeException):
    """Exception raised when an invalid ``location`` is provided."""

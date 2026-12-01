from __future__ import annotations

from erp_models.exceptions import SEInvalidModelException


class SEInvalidRightsDecisionException(SEInvalidModelException):
    """Exception raised when an invalid RightsDecision is provided.

    Notes:
        It is not a ``ValueError``, so that Pydantic does not wrap it in a ``ValidationError``.
    """


class SERightsDecisionInconsistent(SEInvalidRightsDecisionException):
    """Exception raised when ``allowed`` and ``reason`` contradict each other."""


class SERightsDecisionInvalidAllowed(SEInvalidRightsDecisionException):
    """Exception raised when an invalid ``allowed`` is provided."""


class SERightsDecisionInvalidReason(SEInvalidRightsDecisionException):
    """Exception raised when an invalid ``reason`` is provided."""

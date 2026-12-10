from __future__ import annotations

from erp_models.exceptions import SEInvalidModelException


class SEInvalidA2aAgentCardException(SEInvalidModelException):
    """Exception raised when an invalid A2aAgentCard is provided."""


class SEA2aAgentCardInvalidRoot(SEInvalidA2aAgentCardException):
    """Exception raised when an invalid ``root`` is provided."""

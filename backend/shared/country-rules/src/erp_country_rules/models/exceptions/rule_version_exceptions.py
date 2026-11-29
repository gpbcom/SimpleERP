from __future__ import annotations

from erp_models.exceptions import SEInvalidModelException


class SEInvalidRuleVersionException(SEInvalidModelException):
    """Exception raised when an invalid RuleVersion is provided.

    Notes:
        It does not subclass ``ValueError``, so that Pydantic does not wrap it in a ``ValidationError``.
    """


class SERuleVersionEndsBeforeStart(SEInvalidRuleVersionException):
    """Exception raised when a rule version ends before it starts."""


class SERuleVersionInvalidValidFrom(SEInvalidRuleVersionException):
    """Exception raised when an invalid ``valid_from`` is provided."""


class SERuleVersionInvalidValidTo(SEInvalidRuleVersionException):
    """Exception raised when an invalid ``valid_to`` is provided."""


class SERuleVersionInvalidValue(SEInvalidRuleVersionException):
    """Exception raised when an invalid ``value`` is provided."""

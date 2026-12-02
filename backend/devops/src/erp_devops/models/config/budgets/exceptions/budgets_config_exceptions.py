from __future__ import annotations


class SEInvalidBudgetsConfigException(Exception):
    """Exception raised when an invalid BudgetsConfig is provided.

    Notes:
        It subclasses ``Exception`` and not ``ValueError``, so that Pydantic does not wrap it in a
        ``ValidationError``.
    """


class SEBudgetsConfigInvalidDefaultTurnLimit(SEInvalidBudgetsConfigException):
    """Exception raised when an invalid ``default_turn_limit`` is provided."""


class SEBudgetsConfigInvalidTurnLimits(SEInvalidBudgetsConfigException):
    """Exception raised when an invalid ``turn_limits`` is provided."""


class SEBudgetsConfigInvalidWarningThresholdsPct(SEInvalidBudgetsConfigException):
    """Exception raised when an invalid ``warning_thresholds_pct`` is provided."""

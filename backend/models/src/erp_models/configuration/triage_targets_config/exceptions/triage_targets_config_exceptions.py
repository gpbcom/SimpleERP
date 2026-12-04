from __future__ import annotations


class SEInvalidTriageTargetsConfigException(Exception):
    """Exception raised when an invalid TriageTargetsConfig is provided.

    Notes:
        It subclasses ``Exception`` and not ``ValueError``, so that Pydantic does not wrap it in a
        ``ValidationError``.
    """


class SETriageTargetsConfigInvalidCritical(SEInvalidTriageTargetsConfigException):
    """Exception raised when an invalid ``critical`` is provided."""


class SETriageTargetsConfigInvalidHigh(SEInvalidTriageTargetsConfigException):
    """Exception raised when an invalid ``high`` is provided."""


class SETriageTargetsConfigInvalidLow(SEInvalidTriageTargetsConfigException):
    """Exception raised when an invalid ``low`` is provided."""


class SETriageTargetsConfigInvalidNormal(SEInvalidTriageTargetsConfigException):
    """Exception raised when an invalid ``normal`` is provided."""

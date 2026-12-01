from __future__ import annotations


class SEInvalidDevopsConfigException(Exception):
    """Exception raised when an invalid DevopsConfig is provided.

    Notes:
        It subclasses ``Exception`` and not ``ValueError``, so that Pydantic does not wrap it in a
        ``ValidationError``.
    """


class SEDevopsConfigInvalidStore(SEInvalidDevopsConfigException):
    """Exception raised when an invalid ``store`` is provided."""


class SEDevopsConfigInvalidTriageTargets(SEInvalidDevopsConfigException):
    """Exception raised when an invalid ``triage_targets`` is provided."""

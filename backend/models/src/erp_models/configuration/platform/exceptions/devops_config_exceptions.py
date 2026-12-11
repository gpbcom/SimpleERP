from __future__ import annotations


class SEInvalidDevOpsConfigException(Exception):
    """Exception raised when an invalid DevOpsConfig is provided.

    Notes:
        It subclasses ``Exception`` and not ``ValueError``, so that Pydantic does not wrap it in a
        ``ValidationError``.
    """


class SEDevOpsConfigInvalidRequestStatus(SEInvalidDevOpsConfigException):
    """Exception raised when an invalid ``request_status`` is provided."""


class SEDevOpsConfigInvalidDatabase(SEInvalidDevOpsConfigException):
    """Exception raised when an invalid ``database`` is provided."""


class SEDevOpsConfigInvalidTriageTargets(SEInvalidDevOpsConfigException):
    """Exception raised when an invalid ``triage_targets`` is provided."""


class SEDevOpsConfigInvalidVulnerabilityCases(SEInvalidDevOpsConfigException):
    """Exception raised when an invalid ``vulnerability_cases`` is provided."""

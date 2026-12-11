from __future__ import annotations


class SEInvalidQualityTotalsException(Exception):
    """Exception raised when an invalid QualityTotals is provided.

    Notes:
        It subclasses ``Exception`` and not ``ValueError``, so that Pydantic does not wrap it in a
        ``ValidationError``.
    """


class SEQualityTotalsInvalidApprovalKnown(SEInvalidQualityTotalsException):
    """Exception raised when an invalid ``approval_known`` is provided."""


class SEQualityTotalsInvalidApprovalYes(SEInvalidQualityTotalsException):
    """Exception raised when an invalid ``approval_yes`` is provided."""


class SEQualityTotalsInvalidCaseCount(SEInvalidQualityTotalsException):
    """Exception raised when an invalid ``case_count`` is provided."""


class SEQualityTotalsInvalidChecksCases(SEInvalidQualityTotalsException):
    """Exception raised when an invalid ``checks_cases`` is provided."""


class SEQualityTotalsInvalidChecksPassed(SEInvalidQualityTotalsException):
    """Exception raised when an invalid ``checks_passed`` is provided."""


class SEQualityTotalsInvalidChecksRun(SEInvalidQualityTotalsException):
    """Exception raised when an invalid ``checks_run`` is provided."""


class SEQualityTotalsInvalidFirstKnown(SEInvalidQualityTotalsException):
    """Exception raised when an invalid ``first_known`` is provided."""


class SEQualityTotalsInvalidFirstYes(SEInvalidQualityTotalsException):
    """Exception raised when an invalid ``first_yes`` is provided."""


class SEQualityTotalsInvalidKind(SEInvalidQualityTotalsException):
    """Exception raised when an invalid ``kind`` is provided."""


class SEQualityTotalsInvalidRejectedKnown(SEInvalidQualityTotalsException):
    """Exception raised when an invalid ``rejected_known`` is provided."""


class SEQualityTotalsInvalidRejectedSum(SEInvalidQualityTotalsException):
    """Exception raised when an invalid ``rejected_sum`` is provided."""


class SEQualityTotalsInvalidRevisionRuns(SEInvalidQualityTotalsException):
    """Exception raised when an invalid ``revision_runs`` is provided."""


class SEQualityTotalsInvalidRunCount(SEInvalidQualityTotalsException):
    """Exception raised when an invalid ``run_count`` is provided."""


class SEQualityTotalsInvalidShipKnown(SEInvalidQualityTotalsException):
    """Exception raised when an invalid ``ship_known`` is provided."""


class SEQualityTotalsInvalidShipMedianH(SEInvalidQualityTotalsException):
    """Exception raised when an invalid ``ship_median_h`` is provided."""


class SEQualityTotalsInvalidTriageKnown(SEInvalidQualityTotalsException):
    """Exception raised when an invalid ``triage_known`` is provided."""


class SEQualityTotalsInvalidTriageMedianH(SEInvalidQualityTotalsException):
    """Exception raised when an invalid ``triage_median_h`` is provided."""

from __future__ import annotations

from typing import Optional

from erp_models.records.agent.quality_totals import QualityTotals


def a_totals(
    kind: Optional[str] = None,
    run_count: int = 0,
    case_count: int = 0,
    approval_known: int = 0,
    approval_yes: int = 0,
    triage_known: int = 0,
    triage_median_h: Optional[float] = None,
    ship_known: int = 0,
    ship_median_h: Optional[float] = None,
    rejected_known: int = 0,
    rejected_sum: int = 0,
    first_known: int = 0,
    first_yes: int = 0,
    checks_cases: int = 0,
    checks_run: int = 0,
    checks_passed: int = 0,
    revision_runs: int = 0,
) -> QualityTotals:
    """Build the quality totals of a period, all zero but the figures given.

    Args:
        kind (Optional[str]): The kind of work the totals are for, or ``None`` for the whole period.
        run_count (int): The number of runs.
        case_count (int): The number of requests.
        approval_known (int): The requests whose first-time approval is known.
        approval_yes (int): The requests approved the first time.
        triage_known (int): The requests whose time to triage is known.
        triage_median_h (Optional[float]): The median time to triage, in hours.
        ship_known (int): The requests whose time to ship is known.
        ship_median_h (Optional[float]): The median time to ship, in hours.
        rejected_known (int): The requests whose rejected candidates are known.
        rejected_sum (int): The sum of the rejected candidates.
        first_known (int): The requests whose first candidate result is known.
        first_yes (int): The requests whose first candidate passed.
        checks_cases (int): The requests that have spec checks.
        checks_run (int): The spec checks run.
        checks_passed (int): The spec checks passed.
        revision_runs (int): The runs that revise earlier work.

    Returns:
        The totals.
    """
    return QualityTotals(
        kind=kind,
        run_count=run_count,
        case_count=case_count,
        approval_known=approval_known,
        approval_yes=approval_yes,
        triage_known=triage_known,
        triage_median_h=triage_median_h,
        ship_known=ship_known,
        ship_median_h=ship_median_h,
        rejected_known=rejected_known,
        rejected_sum=rejected_sum,
        first_known=first_known,
        first_yes=first_yes,
        checks_cases=checks_cases,
        checks_run=checks_run,
        checks_passed=checks_passed,
        revision_runs=revision_runs,
    )

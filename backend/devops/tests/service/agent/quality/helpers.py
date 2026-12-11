from __future__ import annotations

from datetime import UTC, datetime, timedelta
from decimal import Decimal
from typing import List, Optional

from erp_devops.storage.agent.devops_agent import DevOpsAgentRepository
from erp_models.ids.record_id import RecordId
from erp_models.records.agent.devops_agent.run.enums import WorkKind
from erp_models.records.agent.devops_agent.run.run import DevOpsAgentRun
from erp_models.schema.responses.agent.quality.enums import KpiName
from erp_models.schema.responses.agent.quality.kpi_figure import KpiFigure

REPOSITORY = "acme/erp"
REQUESTED_AT = datetime(2026, 11, 10, 9, 0, tzinfo=UTC)
PERIOD_FROM = datetime(2026, 11, 1, tzinfo=UTC)
PERIOD_TO = datetime(2026, 12, 1, tzinfo=UTC)
STARTED_AT = datetime(2026, 11, 12, 8, 0, tzinfo=UTC)


def a_run(
    run_id: str,
    request: int,
    work_kind: WorkKind = WorkKind.BUG,
    started_at: datetime = STARTED_AT,
    requested_at: Optional[datetime] = REQUESTED_AT,
    user_ticket_at: Optional[datetime] = None,
    released_at: Optional[datetime] = None,
    approved_first_time: Optional[bool] = None,
    first_candidate_passed: Optional[bool] = None,
    revision: Optional[bool] = None,
    candidates_rejected: int = 0,
    spec_checks_run: int = 0,
    spec_checks_passed: int = 0,
) -> DevOpsAgentRun:
    """Build an agent run of the repository ``acme/erp`` with the dates and the quality facts given.

    Args:
        run_id (str): The identifier of the run.
        request (int): The number of the request.
        work_kind (WorkKind): The kind of work.
        started_at (datetime): When the run started.
        requested_at (Optional[datetime]): When the request was made.
        user_ticket_at (Optional[datetime]): When the user ticket was opened.
        released_at (Optional[datetime]): When the work was released.
        approved_first_time (Optional[bool]): Whether the work was approved the first time.
        first_candidate_passed (Optional[bool]): Whether the first candidate passed.
        revision (Optional[bool]): Whether the run revises earlier work.
        candidates_rejected (int): The candidates rejected.
        spec_checks_run (int): The spec checks run.
        spec_checks_passed (int): The spec checks passed.

    Returns:
        The run, which ends ten minutes after it starts.
    """
    return DevOpsAgentRun(
        run_id=RecordId(value=run_id),
        repository=REPOSITORY,
        request=request,
        workflow="build",
        started_at=started_at,
        ended_at=started_at + timedelta(minutes=10),
        turns=5,
        input_tokens=1000,
        output_tokens=100,
        cost_usd=Decimal("0.5"),
        requested_at=requested_at,
        user_ticket_at=user_ticket_at,
        released_at=released_at,
        approved_first_time=approved_first_time,
        first_candidate_passed=first_candidate_passed,
        revision=revision,
        candidates_rejected=candidates_rejected,
        spec_checks_run=spec_checks_run,
        spec_checks_passed=spec_checks_passed,
        work_kind=work_kind,
    )


def hours_after_request(hours: float) -> datetime:
    """Give a moment after the default request date.

    Args:
        hours (float): The hours after the request.

    Returns:
        The moment.
    """
    return REQUESTED_AT + timedelta(hours=hours)


def figure_of(figures: List[KpiFigure], name: KpiName) -> KpiFigure:
    """Find the figure of one KPI.

    Args:
        figures (List[KpiFigure]): The figures to search.
        name (KpiName): The KPI to find.

    Returns:
        The figure of the KPI.
    """
    return next(figure for figure in figures if figure.name is name)


async def store_runs(repository: DevOpsAgentRepository, runs: List[DevOpsAgentRun]) -> None:
    """Store runs one after the other.

    Args:
        repository (DevOpsAgentRepository): The repository to store them in.
        runs (List[DevOpsAgentRun]): The runs to store.
    """
    for run in runs:
        await repository.create(run)

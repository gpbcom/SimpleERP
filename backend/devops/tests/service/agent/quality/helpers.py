from __future__ import annotations

from datetime import UTC, datetime, timedelta
from decimal import Decimal
from pathlib import Path
from typing import List, Optional

from erp_models.ids.record_id import RecordId
from erp_models.records.agent.devops_agent.run.enums import WorkKind
from erp_models.records.agent.devops_agent.run.run import DevOpsAgentRun
from erp_models.records.agent.evaluation_case import EvaluationCase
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


def a_case(
    request_id: int = 1,
    kind: str = "bug",
    user_ticket_at: Optional[datetime] = None,
    released_at: Optional[datetime] = None,
    approved_first_time: Optional[bool] = None,
    candidate_commits_rejected: Optional[int] = None,
    first_candidate_passed: Optional[bool] = None,
    spec_checks_run: int = 0,
    spec_checks_passed: int = 0,
    revision_runs: int = 0,
) -> EvaluationCase:
    return EvaluationCase(
        request_id=request_id,
        kind=kind,
        requested_at=REQUESTED_AT,
        user_ticket_at=user_ticket_at,
        released_at=released_at,
        approved_first_time=approved_first_time,
        candidate_commits_rejected=candidate_commits_rejected,
        first_candidate_passed=first_candidate_passed,
        spec_checks_run=spec_checks_run,
        spec_checks_passed=spec_checks_passed,
        revision_runs=revision_runs,
    )


def hours_after_request(hours: float) -> datetime:
    return REQUESTED_AT + timedelta(hours=hours)


def figure_of(figures: List[KpiFigure], name: KpiName) -> KpiFigure:
    return next(figure for figure in figures if figure.name is name)


def write_runs(path: Path, runs: List[DevOpsAgentRun]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("a", encoding="utf-8") as handle:
        for run in runs:
            handle.write(run.model_dump_json() + "\n")

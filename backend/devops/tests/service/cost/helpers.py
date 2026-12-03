from __future__ import annotations

from datetime import UTC, datetime, timedelta
from decimal import Decimal
from pathlib import Path
from typing import List

from erp_devops.models.devops_agent_runs.devops_agent_run import DevopsAgentRun

REPOSITORY = "acme/erp"
FIRST_START = datetime(2026, 12, 1, 8, 0, tzinfo=UTC)


def a_costed_run(
    run_id: str,
    request: int,
    workflow: str,
    cost: str,
    started_at: datetime = FIRST_START,
    turns: int = 18,
) -> DevopsAgentRun:
    return DevopsAgentRun(
        run_id=run_id,
        repository=REPOSITORY,
        request=request,
        workflow=workflow,
        started_at=started_at,
        ended_at=started_at + timedelta(minutes=12),
        turns=turns,
        input_tokens=1000,
        output_tokens=100,
        cost_usd=Decimal(cost),
    )


def write_runs(path: Path, runs: List[DevopsAgentRun]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("a", encoding="utf-8") as handle:
        for run in runs:
            handle.write(run.model_dump_json() + "\n")

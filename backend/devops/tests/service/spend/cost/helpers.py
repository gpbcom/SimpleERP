from __future__ import annotations

from datetime import UTC, datetime, timedelta
from decimal import Decimal

from erp_models.ids.record_id import RecordId
from erp_models.records.agent.devops_agent.run.run import DevOpsAgentRun

REPOSITORY = "acme/erp"
FIRST_START = datetime(2026, 12, 1, 8, 0, tzinfo=UTC)


def a_costed_run(
    run_id: str,
    request: int,
    workflow: str,
    cost: str,
    started_at: datetime = FIRST_START,
    turns: int = 18,
) -> DevOpsAgentRun:
    """Build an agent run of twelve minutes that cost the given amount.

    Args:
        run_id (str): The identifier of the run.
        request (int): The number of the request the run is for.
        workflow (str): The workflow of the run, which is its kind for the costs.
        cost (str): The cost of the run, as a decimal number.
        started_at (datetime): When the run started.
        turns (int): The number of turns of the run.

    Returns:
        DevOpsAgentRun: The run, ready to be stored.
    """
    return DevOpsAgentRun(
        run_id=RecordId(value=run_id),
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

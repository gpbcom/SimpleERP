from __future__ import annotations

from datetime import UTC, datetime
from decimal import Decimal

from erp_models.ids.record_id import RecordId
from erp_models.records.agent.devops_agent.run.run import DevOpsAgentRun

REQUEST = 313
OTHER_REQUEST = 400
UNKNOWN_REQUEST = 0
WORKFLOW = "triage-and-fix"
OTHER_WORKFLOW = "review"


def a_run(run_id: str, cost: str, request: int = REQUEST, workflow: str = WORKFLOW) -> DevOpsAgentRun:
    return DevOpsAgentRun(
        run_id=RecordId(value=run_id),
        repository="acme/erp",
        request=request,
        workflow=workflow,
        started_at=datetime(2026, 12, 1, 9, 0, tzinfo=UTC),
        ended_at=datetime(2026, 12, 1, 9, 12, tzinfo=UTC),
        turns=18,
        input_tokens=120000,
        output_tokens=9500,
        cost_usd=Decimal(cost),
    )

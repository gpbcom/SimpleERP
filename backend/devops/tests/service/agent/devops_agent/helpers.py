from __future__ import annotations

from datetime import UTC, datetime
from decimal import Decimal
from typing import List, Optional

from erp_models.records.agent.devops_agent_read.devops_agent_read import DevOpsAgentRead
from erp_models.records.agent.devops_agent_right.devops_agent_right import DevOpsAgentRight
from erp_models.records.agent.devops_agent_run.devops_agent_run import DevOpsAgentRun
from erp_models.records.agent.devops_agent_run.enums import ReadTarget, WriteKind
from erp_models.records.agent.devops_agent_write.devops_agent_write import DevOpsAgentWrite
from erp_models.records.platform.audit_entry.enums import ActorRole
from erp_models.schema.requests.agent.right_change.enums import AgentPermission

REPOSITORY = "acme/erp"
RUN_CUSTOMER = "customer-a"
OTHER_CUSTOMER = "customer-b"


def a_run(
    run_id: str = "run-0001",
    reads: Optional[List[DevOpsAgentRead]] = None,
    writes: Optional[List[DevOpsAgentWrite]] = None,
    customer_ref: Optional[str] = None,
    request: int = 313,
) -> DevOpsAgentRun:
    return DevOpsAgentRun(
        run_id=run_id,
        repository=REPOSITORY,
        request=request,
        workflow="triage-and-fix",
        customer_ref=customer_ref,
        started_at=datetime(2026, 12, 1, 9, 0, tzinfo=UTC),
        ended_at=datetime(2026, 12, 1, 9, 12, tzinfo=UTC),
        turns=18,
        input_tokens=120000,
        output_tokens=9500,
        cost_usd=Decimal("0.42"),
        reads=reads if reads is not None else [],
        writes=writes if writes is not None else [],
    )


def file_reads(count: int) -> List[DevOpsAgentRead]:
    return [DevOpsAgentRead(target=ReadTarget.REPOSITORY, reference=f"src/file_{index}.py") for index in range(count)]


def a_pull_request() -> DevOpsAgentWrite:
    return DevOpsAgentWrite(kind=WriteKind.PULL_REQUEST, reference="pull/42")


def a_right(permission: AgentPermission, granted: bool = True) -> DevOpsAgentRight:
    return DevOpsAgentRight(
        repository=REPOSITORY,
        permission=permission,
        granted=granted,
        changed_by=ActorRole.MAINTAINER,
        changed_at=datetime(2026, 11, 30, 8, 0, tzinfo=UTC),
    )

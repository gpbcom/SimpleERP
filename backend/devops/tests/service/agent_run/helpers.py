from __future__ import annotations

from datetime import UTC, datetime
from decimal import Decimal
from typing import List, Optional

from erp_devops.models.audit.enums import ActorRole
from erp_devops.models.rights.agent_right import AgentRight
from erp_devops.models.rights.enums import AgentPermission
from erp_devops.models.runs.agent_read import AgentRead
from erp_devops.models.runs.agent_run import AgentRun
from erp_devops.models.runs.agent_write import AgentWrite
from erp_devops.models.runs.enums import ReadTarget, WriteKind

REPOSITORY = "acme/erp"
RUN_CUSTOMER = "customer-a"
OTHER_CUSTOMER = "customer-b"


def a_run(
    run_id: str = "run-0001",
    reads: Optional[List[AgentRead]] = None,
    writes: Optional[List[AgentWrite]] = None,
    customer_ref: Optional[str] = None,
    request: int = 313,
) -> AgentRun:
    return AgentRun(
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


def file_reads(count: int) -> List[AgentRead]:
    return [AgentRead(target=ReadTarget.REPOSITORY, reference=f"src/file_{index}.py") for index in range(count)]


def a_pull_request() -> AgentWrite:
    return AgentWrite(kind=WriteKind.PULL_REQUEST, reference="pull/42")


def a_right(permission: AgentPermission, granted: bool = True) -> AgentRight:
    return AgentRight(
        repository=REPOSITORY,
        permission=permission,
        granted=granted,
        changed_by=ActorRole.MAINTAINER,
        changed_at=datetime(2026, 11, 30, 8, 0, tzinfo=UTC),
    )

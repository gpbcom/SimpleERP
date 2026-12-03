from __future__ import annotations

from datetime import UTC, datetime
from decimal import Decimal
from typing import List, Optional

from erp_devops.models.audit.enums import ActorRole
from erp_devops.models.devops_agent_reads.devops_agent_read import DevopsAgentRead
from erp_devops.models.devops_agent_rights.devops_agent_right import DevopsAgentRight
from erp_devops.models.devops_agent_runs.devops_agent_run import DevopsAgentRun
from erp_devops.models.devops_agent_runs.enums import ReadTarget, WriteKind
from erp_devops.models.devops_agent_writes.devops_agent_write import DevopsAgentWrite
from erp_devops.models.rights.enums import AgentPermission

REPOSITORY = "acme/erp"
RUN_CUSTOMER = "customer-a"
OTHER_CUSTOMER = "customer-b"


def a_run(
    run_id: str = "run-0001",
    reads: Optional[List[DevopsAgentRead]] = None,
    writes: Optional[List[DevopsAgentWrite]] = None,
    customer_ref: Optional[str] = None,
    request: int = 313,
) -> DevopsAgentRun:
    return DevopsAgentRun(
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


def file_reads(count: int) -> List[DevopsAgentRead]:
    return [DevopsAgentRead(target=ReadTarget.REPOSITORY, reference=f"src/file_{index}.py") for index in range(count)]


def a_pull_request() -> DevopsAgentWrite:
    return DevopsAgentWrite(kind=WriteKind.PULL_REQUEST, reference="pull/42")


def a_right(permission: AgentPermission, granted: bool = True) -> DevopsAgentRight:
    return DevopsAgentRight(
        repository=REPOSITORY,
        permission=permission,
        granted=granted,
        changed_by=ActorRole.MAINTAINER,
        changed_at=datetime(2026, 11, 30, 8, 0, tzinfo=UTC),
    )

from __future__ import annotations

from datetime import UTC, datetime, timedelta
from decimal import Decimal
from typing import List, Optional

from erp_models.ids.record_id import RecordId
from erp_models.records.agent.devops_agent.right import DevOpsAgentRight
from erp_models.records.agent.devops_agent.run.enums import ReadTarget, WorkKind, WriteKind
from erp_models.records.agent.devops_agent.run.read import DevOpsAgentRead
from erp_models.records.agent.devops_agent.run.run import DevOpsAgentRun
from erp_models.records.agent.devops_agent.run.write import DevOpsAgentWrite
from erp_models.records.platform.audit.enums import ActorRole
from erp_models.schema.requests.agent.devops_agent.enums import AgentPermission

REPOSITORY = "acme/shop"
REQUESTED_AT = datetime(2026, 11, 10, 9, 0, tzinfo=UTC)
STARTED_AT = datetime(2026, 11, 12, 8, 0, tzinfo=UTC)
PERIOD_FROM = datetime(2026, 11, 1, tzinfo=UTC)
PERIOD_TO = datetime(2026, 12, 1, tzinfo=UTC)


def hours_after_request(hours: int) -> datetime:
    """Give the time that is some hours after the request of the tests was made.

    Args:
        hours (int): The number of hours after ``REQUESTED_AT``.

    Returns:
        datetime: The time, with its time zone.
    """
    return REQUESTED_AT + timedelta(hours=hours)


def a_run(
    run_id: str = "run-1",
    request: int = 7,
    repository: str = REPOSITORY,
    workflow: str = "triage",
    started_at: datetime = STARTED_AT,
    cost_usd: Decimal = Decimal("0.42"),
    customer_ref: Optional[RecordId] = None,
    reads: Optional[List[DevOpsAgentRead]] = None,
    writes: Optional[List[DevOpsAgentWrite]] = None,
    requested_at: Optional[datetime] = None,
    user_ticket_at: Optional[datetime] = None,
    released_at: Optional[datetime] = None,
    approved_first_time: Optional[bool] = None,
    first_candidate_passed: Optional[bool] = None,
    revision: Optional[bool] = None,
    candidates_rejected: int = 0,
    spec_checks_run: int = 0,
    spec_checks_passed: int = 0,
    work_kind: Optional[WorkKind] = None,
    turns: int = 3,
) -> DevOpsAgentRun:
    """Build a run of the agent, five minutes long, with the given fields and the default tokens.

    Args:
        run_id (str): The identifier of the run.
        request (int): The number of the request the run works on.
        repository (str): The repository the run works in.
        workflow (str): The workflow of the run.
        started_at (datetime): The time the run started, which sets its end five minutes later.
        cost_usd (Decimal): The cost of the run, in US dollars.
        customer_ref (Optional[RecordId]): The reference of the customer, if any.
        reads (Optional[List[DevOpsAgentRead]]): The reads of the run, none when ``None``.
        writes (Optional[List[DevOpsAgentWrite]]): The writes of the run, one branch when ``None``.
        requested_at (Optional[datetime]): The time the request was made.
        user_ticket_at (Optional[datetime]): The time the user ticket was filed.
        released_at (Optional[datetime]): The time the fix was released.
        approved_first_time (Optional[bool]): Whether the work was approved at the first review.
        first_candidate_passed (Optional[bool]): Whether the first candidate passed.
        revision (Optional[bool]): Whether the run is a revision.
        candidates_rejected (int): The number of candidates that were rejected.
        spec_checks_run (int): The number of specification checks that ran.
        spec_checks_passed (int): The number of specification checks that passed.
        work_kind (Optional[WorkKind]): The kind of the work, if any.
        turns (int): The number of turns of the run.

    Returns:
        DevOpsAgentRun: The run.
    """
    return DevOpsAgentRun(
        run_id=RecordId(value=run_id),
        repository=repository,
        request=request,
        workflow=workflow,
        customer_ref=customer_ref,
        started_at=started_at,
        ended_at=started_at + timedelta(minutes=5),
        turns=turns,
        input_tokens=1200,
        output_tokens=300,
        cost_usd=cost_usd,
        reads=reads if reads is not None else [],
        writes=writes if writes is not None else [DevOpsAgentWrite(kind=WriteKind.BRANCH, reference="agent/fix-7")],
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


def file_reads(count: int) -> List[DevOpsAgentRead]:
    """Build reads of repository files.

    Args:
        count (int): The number of reads.

    Returns:
        List[DevOpsAgentRead]: The reads, of ``src/file_0.py`` onwards.
    """
    return [DevOpsAgentRead(target=ReadTarget.REPOSITORY, reference=f"src/file_{index}.py") for index in range(count)]


def a_right(
    permission: AgentPermission = AgentPermission.CONTENTS,
    granted: bool = True,
    repository: str = REPOSITORY,
    minute: int = 0,
) -> DevOpsAgentRight:
    """Build a right of the agent on a repository, changed by a maintainer at a minute of 1 January 2026.

    Args:
        permission (AgentPermission): The permission the right is about.
        granted (bool): Whether the permission is granted.
        repository (str): The repository the right is about.
        minute (int): The minute of 10:00 at which the right was changed.

    Returns:
        DevOpsAgentRight: The right.
    """
    return DevOpsAgentRight(
        repository=repository,
        permission=permission,
        granted=granted,
        changed_by=ActorRole.MAINTAINER,
        changed_at=datetime(2026, 1, 1, 10, minute, tzinfo=UTC),
    )

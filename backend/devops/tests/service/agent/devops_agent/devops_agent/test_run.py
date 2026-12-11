from __future__ import annotations

from typing import List, Optional

import pytest

from erp_devops.service.agent.devops_agent import DevOpsAgentService
from erp_devops.service.agent.exceptions import (
    SEDevOpsAgentRunDuplicateError,
    SEDevOpsAgentRunError,
)
from erp_devops.service.platform.audit import AuditService
from erp_devops.storage.agent.devops_agent import DevOpsAgentRepository
from erp_models.ids.record_id import RecordId
from erp_models.records.agent.devops_agent.run.enums import ReadTarget, WriteKind
from erp_models.records.agent.devops_agent.run.read import DevOpsAgentRead
from erp_models.records.agent.devops_agent.run.write import DevOpsAgentWrite
from erp_models.records.platform.audit.entry import AuditEntry
from erp_models.records.platform.audit.enums import AuditDecision, AuditKind
from erp_models.schema.requests.agent.devops_agent.enums import AgentPermission
from erp_models.schema.requests.platform.audit.query import AuditQuery
from tests.service.agent.devops_agent.helpers import (
    OTHER_CUSTOMER,
    REPOSITORY,
    RUN_CUSTOMER,
    a_pull_request,
    a_right,
    a_run,
    file_reads,
)


class TestDevOpsAgentService:
    def test_the_duplicate_error_belongs_to_the_run_error_family(self) -> None:
        assert issubclass(SEDevOpsAgentRunDuplicateError, SEDevOpsAgentRunError)

    async def entries(self, audit_service: AuditService, kind: AuditKind) -> List[AuditEntry]:
        return (await audit_service.list(AuditQuery(kind=kind, limit=200))).entries

    async def test_a_run_shaped_like_the_example_leaves_exactly_one_record_that_get_returns_equal(
        self, run_service: DevOpsAgentService, devops_agent_repository: DevOpsAgentRepository
    ) -> None:
        await devops_agent_repository.create_right(a_right(AgentPermission.PULL_REQUESTS))
        run = a_run(reads=file_reads(14), writes=[a_pull_request()])

        recorded = await run_service.create(run)

        assert recorded == run
        assert await run_service.get(RecordId(value="run-0001")) == run
        assert await run_service.list(313) == [run]

    async def test_recording_the_same_run_twice_is_refused(self, run_service: DevOpsAgentService) -> None:
        await run_service.create(a_run())

        with pytest.raises(SEDevOpsAgentRunDuplicateError):
            await run_service.create(a_run())

        assert len(await run_service.list(313)) == 1

    async def test_a_refused_duplicate_audits_nothing_more(
        self, run_service: DevOpsAgentService, audit_service: AuditService
    ) -> None:
        await run_service.create(a_run(reads=file_reads(2)))
        total = (await audit_service.list(AuditQuery())).total

        with pytest.raises(SEDevOpsAgentRunDuplicateError):
            await run_service.create(a_run(reads=file_reads(2)))

        assert (await audit_service.list(AuditQuery())).total == total

    async def test_getting_an_unknown_run_gives_none(self, run_service: DevOpsAgentService) -> None:
        assert await run_service.get(RecordId(value="run-unknown")) is None

    async def test_runs_are_listed_by_request_in_recorded_order(self, run_service: DevOpsAgentService) -> None:
        first = await run_service.create(a_run(run_id="run-1", request=313))
        await run_service.create(a_run(run_id="run-other", request=400))
        second = await run_service.create(a_run(run_id="run-2", request=313))

        assert await run_service.list(313) == [first, second]
        assert await run_service.list(999) == []

    async def test_a_run_is_audited_as_recorded_before_its_reads_and_its_writes(
        self,
        run_service: DevOpsAgentService,
        audit_service: AuditService,
        devops_agent_repository: DevOpsAgentRepository,
    ) -> None:
        await devops_agent_repository.create_right(a_right(AgentPermission.PULL_REQUESTS))
        await run_service.create(a_run(reads=file_reads(2), writes=[a_pull_request()]))

        entries = (await audit_service.list(AuditQuery(limit=200))).entries

        assert [entry.kind for entry in entries] == [
            AuditKind.RUN_RECORDED,
            AuditKind.READ,
            AuditKind.READ,
            AuditKind.WRITE,
        ]
        recorded = entries[0]
        assert recorded.run_id == RecordId(value="run-0001")
        assert recorded.request == 313
        assert recorded.repository == REPOSITORY
        assert recorded.subject == "triage-and-fix"

    async def test_every_read_is_audited_in_order_with_its_reference(
        self, run_service: DevOpsAgentService, audit_service: AuditService
    ) -> None:
        run = a_run(reads=file_reads(14))

        await run_service.create(run)

        reads = await self.entries(audit_service, AuditKind.READ)
        assert [entry.subject for entry in reads] == [read.reference for read in run.reads]
        assert all(entry.run_id == RecordId(value="run-0001") for entry in reads)
        assert all(entry.decision is AuditDecision.ALLOWED for entry in reads)

    @pytest.mark.parametrize("target", [ReadTarget.REPOSITORY, ReadTarget.SPECS])
    async def test_a_read_of_the_repository_or_the_specifications_is_allowed(
        self, run_service: DevOpsAgentService, audit_service: AuditService, target: ReadTarget
    ) -> None:
        await run_service.create(a_run(reads=[DevOpsAgentRead(target=target, reference="docs/readme.md")]))

        [entry] = await self.entries(audit_service, AuditKind.READ)
        assert entry.decision is AuditDecision.ALLOWED

    async def test_a_run_reading_another_customers_masked_copy_has_that_read_refused_and_the_others_allowed(
        self,
        run_service: DevOpsAgentService,
        audit_service: AuditService,
        devops_agent_repository: DevOpsAgentRepository,
    ) -> None:
        await devops_agent_repository.create_right(a_right(AgentPermission.MASKED_COPY_READ))
        reads = [
            *file_reads(2),
            DevOpsAgentRead(target=ReadTarget.MASKED_COPY, reference="copy-own", customer_ref=RUN_CUSTOMER),
            DevOpsAgentRead(target=ReadTarget.MASKED_COPY, reference="copy-other", customer_ref=OTHER_CUSTOMER),
            *file_reads(1),
        ]

        await run_service.create(a_run(reads=reads, customer_ref=RUN_CUSTOMER))

        decisions = {entry.subject: entry.decision for entry in await self.entries(audit_service, AuditKind.READ)}
        assert decisions.pop("copy-other") is AuditDecision.REFUSED
        assert decisions.pop("copy-own") is AuditDecision.ALLOWED
        assert set(decisions.values()) == {AuditDecision.ALLOWED}
        assert len(decisions) == 2

    async def test_a_masked_copy_read_is_refused_when_the_right_was_never_granted(
        self, run_service: DevOpsAgentService, audit_service: AuditService
    ) -> None:
        read = DevOpsAgentRead(target=ReadTarget.MASKED_COPY, reference="copy-own", customer_ref=RUN_CUSTOMER)

        await run_service.create(a_run(reads=[read], customer_ref=RUN_CUSTOMER))

        [entry] = await self.entries(audit_service, AuditKind.READ)
        assert entry.decision is AuditDecision.REFUSED

    async def test_a_masked_copy_read_is_refused_when_the_right_was_revoked(
        self,
        run_service: DevOpsAgentService,
        audit_service: AuditService,
        devops_agent_repository: DevOpsAgentRepository,
    ) -> None:
        await devops_agent_repository.create_right(a_right(AgentPermission.MASKED_COPY_READ))
        await devops_agent_repository.create_right(a_right(AgentPermission.MASKED_COPY_READ, granted=False))
        read = DevOpsAgentRead(target=ReadTarget.MASKED_COPY, reference="copy-own", customer_ref=RUN_CUSTOMER)

        await run_service.create(a_run(reads=[read], customer_ref=RUN_CUSTOMER))

        [entry] = await self.entries(audit_service, AuditKind.READ)
        assert entry.decision is AuditDecision.REFUSED

    async def test_a_masked_copy_read_in_a_run_with_no_customer_is_refused(
        self,
        run_service: DevOpsAgentService,
        audit_service: AuditService,
        devops_agent_repository: DevOpsAgentRepository,
    ) -> None:
        await devops_agent_repository.create_right(a_right(AgentPermission.MASKED_COPY_READ))
        read = DevOpsAgentRead(target=ReadTarget.MASKED_COPY, reference="copy-own", customer_ref=RUN_CUSTOMER)

        await run_service.create(a_run(reads=[read]))

        [entry] = await self.entries(audit_service, AuditKind.READ)
        assert entry.decision is AuditDecision.REFUSED

    async def test_the_audit_of_reads_returns_every_read_allowed_and_refused(
        self, run_service: DevOpsAgentService, audit_service: AuditService
    ) -> None:
        masked = DevOpsAgentRead(target=ReadTarget.MASKED_COPY, reference="copy-other", customer_ref=OTHER_CUSTOMER)
        run = a_run(reads=[*file_reads(14), masked], customer_ref=RUN_CUSTOMER)

        await run_service.create(run)

        page = await audit_service.list(AuditQuery(kind=AuditKind.READ, limit=200))
        assert page.total == 15
        assert [entry.subject for entry in page.entries] == [read.reference for read in run.reads]
        assert [entry.decision for entry in page.entries].count(AuditDecision.REFUSED) == 1

    @pytest.mark.parametrize(
        ("kind", "permission"),
        [
            (WriteKind.BRANCH, AgentPermission.CONTENTS),
            (WriteKind.PULL_REQUEST, AgentPermission.PULL_REQUESTS),
            (WriteKind.ISSUE, AgentPermission.ISSUES),
            (WriteKind.COMMENT, AgentPermission.ISSUES),
        ],
    )
    async def test_a_write_is_allowed_when_its_right_is_granted_and_refused_otherwise(
        self,
        run_service: DevOpsAgentService,
        audit_service: AuditService,
        devops_agent_repository: DevOpsAgentRepository,
        kind: WriteKind,
        permission: AgentPermission,
    ) -> None:
        await devops_agent_repository.create_right(a_right(permission))
        others = [other for other in AgentPermission if other is not permission]
        for other in others:
            await devops_agent_repository.create_right(a_right(other, granted=False))

        await run_service.create(a_run(writes=[DevOpsAgentWrite(kind=kind, reference="target-1")]))

        [entry] = await self.entries(audit_service, AuditKind.WRITE)
        assert entry.decision is AuditDecision.ALLOWED
        assert entry.subject == "target-1"

    @pytest.mark.parametrize(
        ("kind", "wrong_permission"),
        [
            (WriteKind.BRANCH, AgentPermission.PULL_REQUESTS),
            (WriteKind.PULL_REQUEST, AgentPermission.CONTENTS),
            (WriteKind.ISSUE, AgentPermission.CONTENTS),
            (WriteKind.COMMENT, AgentPermission.PULL_REQUESTS),
        ],
    )
    async def test_a_write_without_its_own_right_is_refused_even_when_another_right_is_granted(
        self,
        run_service: DevOpsAgentService,
        audit_service: AuditService,
        devops_agent_repository: DevOpsAgentRepository,
        kind: WriteKind,
        wrong_permission: AgentPermission,
    ) -> None:
        await devops_agent_repository.create_right(a_right(wrong_permission))

        await run_service.create(a_run(writes=[DevOpsAgentWrite(kind=kind, reference="target-1")]))

        [entry] = await self.entries(audit_service, AuditKind.WRITE)
        assert entry.decision is AuditDecision.REFUSED

    async def test_writes_are_audited_in_order_after_the_reads(
        self,
        run_service: DevOpsAgentService,
        audit_service: AuditService,
        devops_agent_repository: DevOpsAgentRepository,
    ) -> None:
        await devops_agent_repository.create_right(a_right(AgentPermission.CONTENTS))
        writes = [
            DevOpsAgentWrite(kind=WriteKind.BRANCH, reference="branch-1"),
            DevOpsAgentWrite(kind=WriteKind.PULL_REQUEST, reference="pull/42"),
        ]

        await run_service.create(a_run(reads=file_reads(1), writes=writes))

        entries = (await audit_service.list(AuditQuery(limit=200))).entries
        assert [entry.kind for entry in entries[-2:]] == [AuditKind.WRITE, AuditKind.WRITE]
        assert [entry.subject for entry in entries[-2:]] == ["branch-1", "pull/42"]
        assert [entry.decision for entry in entries[-2:]] == [AuditDecision.ALLOWED, AuditDecision.REFUSED]

    async def test_no_audit_entry_holds_anything_but_references(
        self,
        run_service: DevOpsAgentService,
        audit_service: AuditService,
        devops_agent_repository: DevOpsAgentRepository,
    ) -> None:
        await devops_agent_repository.create_right(a_right(AgentPermission.PULL_REQUESTS))
        run = a_run(reads=file_reads(3), writes=[a_pull_request()])
        await run_service.create(run)
        references = {"run-0001", REPOSITORY, "triage-and-fix", "pull/42", *[read.reference for read in run.reads]}

        entries = (await audit_service.list(AuditQuery(limit=200))).entries

        assert len(entries) == 5
        for entry in entries:
            assert set(entry.model_dump()) == set(AuditEntry.model_fields)
            assert entry.subject in references
            assert entry.run_id == RecordId(value="run-0001")
            assert entry.repository in (None, REPOSITORY)

    @pytest.mark.parametrize(
        ("run_customer", "target_customer", "decision"),
        [
            (RUN_CUSTOMER, RUN_CUSTOMER, AuditDecision.ALLOWED),
            (RUN_CUSTOMER, OTHER_CUSTOMER, AuditDecision.REFUSED),
            (None, RUN_CUSTOMER, AuditDecision.REFUSED),
            (RUN_CUSTOMER, None, AuditDecision.REFUSED),
        ],
    )
    async def test_a_masked_copy_read_is_decided_on_the_customer_references_as_record_ids(
        self,
        run_service: DevOpsAgentService,
        devops_agent_repository: DevOpsAgentRepository,
        run_customer: Optional[RecordId],
        target_customer: Optional[RecordId],
        decision: AuditDecision,
    ) -> None:
        await devops_agent_repository.create_right(a_right(AgentPermission.MASKED_COPY_READ))

        decided = await run_service.decide_read(REPOSITORY, run_customer, ReadTarget.MASKED_COPY, target_customer)

        assert decided is decision

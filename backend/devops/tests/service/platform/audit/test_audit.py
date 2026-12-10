from __future__ import annotations

import logging
import re
from datetime import UTC, datetime, timedelta
from typing import List

import pytest

from erp_devops.service.platform.audit import AuditService
from erp_devops.storage.platform.audit import AuditRepository
from erp_models.ids.record_id import RecordId
from erp_models.records.platform.audit.enums import ActorRole, AuditDecision, AuditKind
from erp_models.records.platform.audit.exceptions import SEInvalidAuditEntryException
from erp_models.schema.requests.platform.audit.query import AuditQuery


class TestAuditService:
    async def test_a_recorded_entry_has_a_fresh_uuid_hex_identifier(self, audit_service: AuditService) -> None:
        first = await audit_service.record(
            AuditKind.READ, AuditDecision.ALLOWED, run_id=RecordId(value="run-1"), subject="README.md"
        )
        second = await audit_service.record(
            AuditKind.READ, AuditDecision.ALLOWED, run_id=RecordId(value="run-1"), subject="README.md"
        )

        assert re.fullmatch(r"[0-9a-f]{32}", first.entry_id.value)
        assert re.fullmatch(r"[0-9a-f]{32}", second.entry_id.value)
        assert first.entry_id != second.entry_id

    async def test_a_recorded_entry_is_stamped_with_an_aware_utc_time_close_to_now(
        self, audit_service: AuditService
    ) -> None:
        before = datetime.now(UTC)

        entry = await audit_service.record(
            AuditKind.WRITE, AuditDecision.ALLOWED, run_id=RecordId(value="run-1"), subject="pr-1"
        )

        after = datetime.now(UTC)
        assert entry.at.utcoffset() == timedelta(0)
        assert before - timedelta(seconds=1) <= entry.at <= after + timedelta(seconds=1)

    async def test_a_recorded_entry_keeps_every_field_given(self, audit_service: AuditService) -> None:
        entry = await audit_service.record(
            AuditKind.RIGHT_CHANGED,
            AuditDecision.ALLOWED,
            request=313,
            repository="acme/erp",
            subject="contents",
            actor=ActorRole.MAINTAINER,
        )

        assert entry.kind is AuditKind.RIGHT_CHANGED
        assert entry.decision is AuditDecision.ALLOWED
        assert entry.request == 313
        assert entry.repository == "acme/erp"
        assert entry.subject == "contents"
        assert entry.actor is ActorRole.MAINTAINER
        assert entry.run_id is None

    async def test_a_recorded_entry_is_appended_to_the_repository(
        self, audit_service: AuditService, audit_repository: AuditRepository
    ) -> None:
        entry = await audit_service.record(
            AuditKind.READ, AuditDecision.REFUSED, run_id=RecordId(value="run-1"), subject="masked-1"
        )

        assert (await audit_repository.list(AuditQuery())) == [entry]

    async def test_an_entry_missing_what_its_kind_needs_is_refused_and_not_stored(
        self, audit_service: AuditService, audit_repository: AuditRepository
    ) -> None:
        with pytest.raises(SEInvalidAuditEntryException):
            await audit_service.record(AuditKind.READ, AuditDecision.ALLOWED, subject="README.md")

        assert len(await audit_repository.list(AuditQuery())) == 0

    async def test_a_query_with_no_filter_returns_every_entry_oldest_first(self, audit_service: AuditService) -> None:
        recorded = [
            await audit_service.record(
                AuditKind.READ, AuditDecision.ALLOWED, run_id=RecordId(value="run-1"), subject=f"file-{index}"
            )
            for index in range(3)
        ]

        page = await audit_service.list(AuditQuery())

        assert page.entries == recorded
        assert page.total == 3

    async def test_a_query_by_kind_returns_only_that_kind(self, audit_service: AuditService) -> None:
        await audit_service.record(
            AuditKind.RUN_RECORDED, AuditDecision.ALLOWED, run_id=RecordId(value="run-1"), subject="workflow"
        )
        read = await audit_service.record(
            AuditKind.READ, AuditDecision.ALLOWED, run_id=RecordId(value="run-1"), subject="README.md"
        )
        await audit_service.record(
            AuditKind.WRITE, AuditDecision.ALLOWED, run_id=RecordId(value="run-1"), subject="pr-1"
        )

        page = await audit_service.list(AuditQuery(kind=AuditKind.READ))

        assert page.entries == [read]
        assert page.total == 1

    async def test_a_query_by_kind_returns_the_reads_that_were_refused_too(self, audit_service: AuditService) -> None:
        allowed = await audit_service.record(
            AuditKind.READ, AuditDecision.ALLOWED, run_id=RecordId(value="run-1"), subject="README.md"
        )
        refused = await audit_service.record(
            AuditKind.READ, AuditDecision.REFUSED, run_id=RecordId(value="run-1"), subject="masked-1"
        )

        page = await audit_service.list(AuditQuery(kind=AuditKind.READ))

        assert page.entries == [allowed, refused]

    async def test_a_query_by_run_returns_only_the_entries_of_that_run(self, audit_service: AuditService) -> None:
        await audit_service.record(
            AuditKind.READ, AuditDecision.ALLOWED, run_id=RecordId(value="run-1"), subject="README.md"
        )
        mine = await audit_service.record(
            AuditKind.READ, AuditDecision.ALLOWED, run_id=RecordId(value="run-2"), subject="README.md"
        )

        assert (await audit_service.list(AuditQuery(run_id=RecordId(value="run-2")))).entries == [mine]

    @pytest.mark.parametrize(
        ("offset", "limit", "expected"),
        [(0, 4, [0, 1, 2, 3]), (4, 4, [4, 5, 6, 7]), (8, 4, [8, 9]), (10, 4, []), (3, 2, [3, 4])],
    )
    async def test_paging_returns_the_right_slice_and_the_total_of_all_matches(
        self, audit_service: AuditService, offset: int, limit: int, expected: List[int]
    ) -> None:
        recorded = [
            await audit_service.record(
                AuditKind.READ, AuditDecision.ALLOWED, run_id=RecordId(value="run-1"), subject=f"file-{index}"
            )
            for index in range(10)
        ]

        page = await audit_service.list(AuditQuery(kind=AuditKind.READ, offset=offset, limit=limit))

        assert page.entries == [recorded[index] for index in expected]
        assert page.total == 10
        assert page.offset == offset
        assert page.limit == limit

    @pytest.mark.parametrize("operation", ["record", "get", "list"])
    async def test_the_first_record_of_each_public_method_is_an_info_start_line(
        self, caplog: pytest.LogCaptureFixture, audit_service: AuditService, operation: str
    ) -> None:
        with caplog.at_level(logging.DEBUG):
            match operation:
                case "record":
                    await audit_service.record(
                        AuditKind.READ, AuditDecision.ALLOWED, run_id=RecordId(value="run-1"), subject="README.md"
                    )
                case "get":
                    await audit_service.get(RecordId(value="0" * 32))
                case _:
                    await audit_service.list(AuditQuery())

        assert caplog.records[0].levelno == logging.INFO
        assert caplog.records[0].getMessage().startswith("Start ")

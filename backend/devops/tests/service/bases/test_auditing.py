from __future__ import annotations

from datetime import UTC, datetime, timedelta
from pathlib import Path

from erp_devops.storage.platform.audit import AuditRepository
from erp_models.records.platform.audit_entry.enums import ActorRole, AuditDecision, AuditKind
from erp_models.schema.requests.platform.audit_query.audit_query import AuditQuery
from tests.support.audit.sample_auditing import SampleAuditingService


class TestAuditingService:
    def a_service(self, tmp_path: Path) -> SampleAuditingService:
        return SampleAuditingService(AuditRepository(tmp_path / "audit.jsonl"))

    async def test_a_recorded_entry_is_stored_in_the_audit_repository(self, tmp_path: Path) -> None:
        service = self.a_service(tmp_path)

        entry = await service.record_read("README.md", ActorRole.MAINTAINER)

        assert await service.audit.list(AuditQuery()) == [entry]
        assert entry.kind is AuditKind.READ
        assert entry.decision is AuditDecision.ALLOWED
        assert entry.subject == "README.md"
        assert entry.actor is ActorRole.MAINTAINER

    async def test_each_entry_has_its_own_identifier_and_the_current_time(self, tmp_path: Path) -> None:
        service = self.a_service(tmp_path)
        before = datetime.now(UTC)

        first = await service.record_read("a")
        second = await service.record_read("b")

        assert first.entry_id != second.entry_id
        assert len(first.entry_id) == 32
        assert before - timedelta(seconds=1) <= first.at <= datetime.now(UTC)

    async def test_the_operations_of_the_subclass_can_record(self, tmp_path: Path) -> None:
        service = self.a_service(tmp_path)

        await service.create("subject")

        assert [entry.subject for entry in await service.audit.list(AuditQuery())] == ["subject"]

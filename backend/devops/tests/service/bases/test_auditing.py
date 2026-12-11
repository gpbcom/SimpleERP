from __future__ import annotations

import re
from datetime import UTC, datetime, timedelta
from uuid import UUID

from erp_devops.storage.bases.database import Database
from erp_devops.storage.platform.audit import AuditRepository
from erp_models.records.platform.audit.enums import ActorRole, AuditDecision, AuditKind
from erp_models.schema.requests.platform.audit.query import AuditQuery
from tests.support.audit.sample_auditing import SampleAuditingService


class TestAuditingService:
    """The tests of the audit entries that ``AuditingService`` builds and stores."""

    def a_service(self, database: Database) -> SampleAuditingService:
        """Build a sample auditing service on the audit repository of the database.

        Args:
            database (Database): The open database of the test.

        Returns:
            SampleAuditingService: The service under test.
        """
        return SampleAuditingService(AuditRepository(database))

    async def test_a_recorded_entry_is_stored_in_the_audit_repository(self, database: Database) -> None:
        """Check that a recorded read entry is the only one stored, with its subject and actor.

        Args:
            database (Database): The open database of the test.
        """
        service = self.a_service(database)

        entry = await service.record_read("README.md", ActorRole.MAINTAINER)

        assert await service.audit.list(AuditQuery()) == [entry]
        assert entry.kind is AuditKind.READ
        assert entry.decision is AuditDecision.ALLOWED
        assert entry.subject == "README.md"
        assert entry.actor is ActorRole.MAINTAINER

    async def test_each_entry_has_its_own_identifier_and_the_current_time(self, database: Database) -> None:
        """Check that two recorded entries get different 32-digit identifiers and a time close to now.

        Args:
            database (Database): The open database of the test.
        """
        service = self.a_service(database)
        before = datetime.now(UTC)

        first = await service.record_read("a")
        second = await service.record_read("b")

        assert first.entry_id != second.entry_id
        assert len(first.entry_id.value) == 32
        assert before - timedelta(seconds=1) <= first.at <= datetime.now(UTC)

    async def test_an_entry_identifier_is_a_uuid_of_version_7_as_32_hexadecimal_digits(
        self, database: Database
    ) -> None:
        """Check that a built entry has an identifier of 32 lowercase hexadecimal digits that is a UUID of version 7.

        Args:
            database (Database): The open database of the test.
        """
        service = self.a_service(database)

        entry = service.build_read("README.md")

        assert re.fullmatch(r"[0-9a-f]{32}", entry.entry_id.value)
        assert UUID(hex=entry.entry_id.value).version == 7

    async def test_a_recorded_identifier_is_a_uuid_of_version_7_too(self, database: Database) -> None:
        """Check that the identifier of a recorded entry is a UUID of version 7.

        Args:
            database (Database): The open database of the test.
        """
        entry = await self.a_service(database).record_read("README.md")

        assert UUID(hex=entry.entry_id.value).version == 7

    async def test_a_built_entry_is_not_stored(self, database: Database) -> None:
        """Check that building an entry returns it with its subject and actor, but stores nothing.

        Args:
            database (Database): The open database of the test.
        """
        service = self.a_service(database)

        entry = service.build_read("README.md", ActorRole.MAINTAINER)

        assert entry.subject == "README.md"
        assert entry.actor is ActorRole.MAINTAINER
        assert await service.audit.read(entry.entry_id) is None
        assert await service.audit.list(AuditQuery()) == []

    async def test_the_operations_of_the_subclass_can_record(self, database: Database) -> None:
        """Check that the ``create`` operation of the sample subclass records one entry with its subject.

        Args:
            database (Database): The open database of the test.
        """
        service = self.a_service(database)

        await service.create("subject")

        assert [entry.subject for entry in await service.audit.list(AuditQuery())] == ["subject"]

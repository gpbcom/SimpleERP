from __future__ import annotations

import logging
from datetime import timedelta
from typing import List

import pytest

from erp_devops.storage.bases.database import Database
from erp_devops.storage.platform.audit import AuditRepository
from erp_devops.storage.platform.internals.enums import AuditRecord
from erp_models.ids.record_id import RecordId
from erp_models.records.platform.audit.entry import AuditEntry
from erp_models.records.platform.audit.enums import ActorRole, AuditDecision, AuditKind
from erp_models.schema.requests.platform.audit.query import AuditQuery
from tests.storage.platform.audit.helpers import START, an_entry
from tests.support.audit.statement_count import StatementCount


class TestAuditRepository:
    """The tests of the repository of the audit trail."""

    def ours(self, caplog: pytest.LogCaptureFixture) -> List[logging.LogRecord]:
        """Keep the captured records that the service itself logged.

        Args:
            caplog (pytest.LogCaptureFixture): The captured log records.

        Returns:
            List[logging.LogRecord]: The records of the loggers whose name starts with ``erp_devops``.
        """
        return [record for record in caplog.records if record.name.startswith("erp_devops")]

    def ids(self, entries: List[AuditEntry]) -> List[RecordId]:
        """Read the identifier of each entry.

        Args:
            entries (List[AuditEntry]): The entries to read.

        Returns:
            List[RecordId]: The identifiers, in the order of the entries.
        """
        return [entry.entry_id for entry in entries]

    async def test_an_empty_trail_lists_nothing(self, database: Database) -> None:
        """Check that an empty trail lists no entry.

        Args:
            database (Database): The open database of the test.
        """
        assert await AuditRepository(database).list(AuditQuery()) == []

    async def test_an_empty_trail_counts_nothing(self, database: Database) -> None:
        """Check that an empty trail counts zero entries.

        Args:
            database (Database): The open database of the test.
        """
        assert await AuditRepository(database).read(record=AuditRecord.COUNT, query=AuditQuery()) == 0

    async def test_an_appended_entry_is_queried_back(self, database: Database) -> None:
        """Check that creating an entry returns it, and that the list then holds it.

        Args:
            database (Database): The open database of the test.
        """
        repository = AuditRepository(database)
        entry = an_entry(1)

        assert await repository.create(entry) == entry

        assert await repository.list(AuditQuery()) == [entry]

    async def test_an_entry_without_a_run_or_a_request_is_queried_back(self, database: Database) -> None:
        """Check that an entry with no run and no request is stored and read back equal.

        Args:
            database (Database): The open database of the test.
        """
        repository = AuditRepository(database)
        entry = AuditEntry(
            entry_id=RecordId(value=f"{1:032x}"),
            at=START,
            kind=AuditKind.RIGHT_CHANGED,
            decision=AuditDecision.REFUSED,
            repository="acme/shop",
            subject="merge",
            actor=ActorRole.HOSTING_ENGINEER,
        )
        await repository.create(entry)

        assert await repository.list(AuditQuery()) == [entry]

    async def test_every_read_appended_is_returned(self, database: Database) -> None:
        """Check that the ten entries of the read kind are all listed, in the order they were created.

        Args:
            database (Database): The open database of the test.
        """
        repository = AuditRepository(database)
        entries = [an_entry(number) for number in range(1, 11)]
        for entry in entries:
            await repository.create(entry)

        assert await repository.list(AuditQuery(kind=AuditKind.READ)) == entries

    async def test_entries_are_returned_oldest_first(self, database: Database) -> None:
        """Check that entries created out of order are listed from the oldest to the newest.

        Args:
            database (Database): The open database of the test.
        """
        repository = AuditRepository(database)
        for number in (3, 1, 2):
            await repository.create(an_entry(number))

        entries = await repository.list(AuditQuery())

        assert [entry.at for entry in entries] == sorted(entry.at for entry in entries)

    async def test_the_trail_is_seen_by_a_new_repository_on_the_same_database(self, database: Database) -> None:
        """Check that a second repository on the same database lists the entry written by the first.

        Args:
            database (Database): The open database of the test.
        """
        await AuditRepository(database).create(an_entry(1))

        assert len(await AuditRepository(database).list(AuditQuery())) == 1

    async def test_the_entries_are_created_in_one_call_and_in_order(self, database: Database) -> None:
        """Check that ``create`` with a list returns the entries it was given and lists them by time.

        Args:
            database (Database): The open database of the test.
        """
        repository = AuditRepository(database)
        entries = [an_entry(number) for number in (5, 3, 4)]

        created = await repository.create(entries)

        assert created == entries
        assert await repository.list(AuditQuery()) == sorted(entries, key=lambda entry: entry.at)

    async def test_entries_with_the_same_time_keep_the_order_they_were_given(self, database: Database) -> None:
        """Check that five entries made at the same time are listed in the order they were given.

        Args:
            database (Database): The open database of the test.
        """
        repository = AuditRepository(database)
        entries = [
            an_entry(number).model_copy(update={"at": START, "entry_id": RecordId(value=f"{number:032x}")})
            for number in range(1, 6)
        ]

        await repository.create(entries)

        assert self.ids(await repository.list(AuditQuery())) == self.ids(entries)

    async def test_the_kind_filter_keeps_that_kind_only(self, database: Database) -> None:
        """Check that filtering on the write kind lists only the write entry.

        Args:
            database (Database): The open database of the test.
        """
        repository = AuditRepository(database)
        await repository.create(an_entry(1, kind=AuditKind.READ))
        await repository.create(an_entry(2, kind=AuditKind.WRITE))

        entries = await repository.list(AuditQuery(kind=AuditKind.WRITE))

        assert [entry.kind for entry in entries] == [AuditKind.WRITE]

    async def test_the_request_filter_keeps_that_request_only(self, database: Database) -> None:
        """Check that filtering on request 8 lists only its entry, and not the entries of another request or of none.

        Args:
            database (Database): The open database of the test.
        """
        repository = AuditRepository(database)
        await repository.create(an_entry(1, request=7))
        await repository.create(an_entry(2, request=8))
        await repository.create(an_entry(3, request=None))

        entries = await repository.list(AuditQuery(request=8))

        assert [entry.request for entry in entries] == [8]

    async def test_the_run_filter_keeps_that_run_only(self, database: Database) -> None:
        """Check that filtering on a run lists only the entry of that run.

        Args:
            database (Database): The open database of the test.
        """
        repository = AuditRepository(database)
        await repository.create(an_entry(1, run_id="run-1"))
        await repository.create(an_entry(2, run_id="run-2"))

        entries = await repository.list(AuditQuery(run_id=RecordId(value="run-2")))

        assert [entry.run_id for entry in entries] == [RecordId(value="run-2")]

    async def test_the_since_bound_is_inclusive(self, database: Database) -> None:
        """Check that the ``since`` bound keeps the entry made exactly at that time and the later ones.

        Args:
            database (Database): The open database of the test.
        """
        repository = AuditRepository(database)
        for number in (1, 2, 3):
            await repository.create(an_entry(number))

        entries = await repository.list(AuditQuery(since=START + timedelta(minutes=2)))

        assert self.ids(entries) == [RecordId(value=f"{2:032x}"), RecordId(value=f"{3:032x}")]

    async def test_the_until_bound_is_inclusive(self, database: Database) -> None:
        """Check that the ``until`` bound keeps the entry made exactly at that time and the earlier ones.

        Args:
            database (Database): The open database of the test.
        """
        repository = AuditRepository(database)
        for number in (1, 2, 3):
            await repository.create(an_entry(number))

        entries = await repository.list(AuditQuery(until=START + timedelta(minutes=2)))

        assert self.ids(entries) == [RecordId(value=f"{1:032x}"), RecordId(value=f"{2:032x}")]

    async def test_every_filter_given_must_match(self, database: Database) -> None:
        """Check that with a kind and a request, only the entry that has both is listed.

        Args:
            database (Database): The open database of the test.
        """
        repository = AuditRepository(database)
        await repository.create(an_entry(1, kind=AuditKind.READ, request=7))
        await repository.create(an_entry(2, kind=AuditKind.WRITE, request=7))
        await repository.create(an_entry(3, kind=AuditKind.READ, request=8))

        entries = await repository.list(AuditQuery(kind=AuditKind.READ, request=7))

        assert self.ids(entries) == [RecordId(value=f"{1:032x}")]

    @pytest.mark.parametrize(
        ("offset", "limit", "expected"),
        [(0, 3, [1, 2, 3]), (2, 3, [3, 4, 5]), (5, 3, [6, 7]), (7, 3, []), (0, 50, [1, 2, 3, 4, 5, 6, 7])],
    )
    async def test_the_list_gives_the_one_page_the_query_asks_for(
        self, database: Database, offset: int, limit: int, expected: List[int]
    ) -> None:
        """Check that the list returns the entries from the offset, up to the limit, out of seven.

        Args:
            database (Database): The open database of the test.
            offset (int): The offset of the query.
            limit (int): The limit of the query.
            expected (List[int]): The numbers of the entries the page must hold.
        """
        repository = AuditRepository(database)
        for number in range(1, 8):
            await repository.create(an_entry(number))

        entries = await repository.list(AuditQuery(offset=offset, limit=limit))

        assert self.ids(entries) == [RecordId(value=f"{number:032x}") for number in expected]

    async def test_the_count_ignores_the_paging_and_follows_the_filters(self, database: Database) -> None:
        """Check that the count does not depend on the offset and the limit, and follows the kind and the time filters.

        Args:
            database (Database): The open database of the test.
        """
        repository = AuditRepository(database)
        for number in range(1, 8):
            await repository.create(an_entry(number, kind=AuditKind.READ if number % 2 else AuditKind.WRITE))

        assert await repository.read(record=AuditRecord.COUNT, query=AuditQuery(offset=2, limit=3)) == 7
        assert (
            await repository.read(record=AuditRecord.COUNT, query=AuditQuery(kind=AuditKind.READ, offset=1, limit=1))
            == 4
        )
        assert (
            await repository.read(record=AuditRecord.COUNT, query=AuditQuery(since=START + timedelta(minutes=6))) == 2
        )

    async def test_an_entry_is_read_by_its_identifier(self, database: Database) -> None:
        """Check that an entry is read by its identifier, and that an identifier nobody has gives none.

        Args:
            database (Database): The open database of the test.
        """
        repository = AuditRepository(database)
        entry = an_entry(1)
        await repository.create(entry)

        assert await repository.read(entry.entry_id) == entry
        assert await repository.read(RecordId(value=f"{2:032x}")) is None

    @pytest.mark.parametrize("value", ["x", "not-an-identifier", "g" * 32, "0" * 31, "0" * 33, "A" * 32])
    async def test_an_identifier_that_is_no_32_hexadecimal_digits_is_not_found(
        self, database: Database, value: str
    ) -> None:
        """Check that reading an identifier that is not 32 lower case hexadecimal digits gives none.

        Args:
            database (Database): The open database of the test.
            value (str): The text that is not a valid identifier.
        """
        assert await AuditRepository(database).read(RecordId(value=value)) is None

    @pytest.mark.parametrize("operation", ["create", "create_list", "read", "list", "count"])
    async def test_the_first_record_of_each_public_method_is_an_info_start_line(
        self, database: Database, caplog: pytest.LogCaptureFixture, operation: str
    ) -> None:
        """Check that each public method writes an ``INFO`` line starting with ``Start`` before any other record.

        Args:
            database (Database): The open database of the test.
            caplog (pytest.LogCaptureFixture): The captured log records.
            operation (str): The public method called.
        """
        repository = AuditRepository(database)

        with caplog.at_level(logging.DEBUG):
            match operation:
                case "create":
                    await repository.create(an_entry(1))
                case "create_list":
                    await repository.create([an_entry(1)])
                case "read":
                    await repository.read(RecordId(value=f"{1:032x}"))
                case "list":
                    await repository.list(AuditQuery())
                case _:
                    await repository.read(record=AuditRecord.COUNT, query=AuditQuery())

        first = self.ours(caplog)[0]
        assert first.levelno == logging.INFO
        assert first.getMessage().startswith("Start ")

    async def test_an_empty_list_creates_nothing_and_sends_no_statement(
        self, database: Database, statements: StatementCount
    ) -> None:
        """Check that creating an empty list returns an empty list and runs no statement.

        Args:
            database (Database): The open database of the test.
            statements (StatementCount): The counter of the statements the database receives.
        """
        repository = AuditRepository(database)
        statements.reset()

        assert await repository.create([]) == []

        assert statements.count == 0

    async def test_a_read_without_key_or_record_gives_none_and_sends_no_statement(
        self, database: Database, statements: StatementCount
    ) -> None:
        """Check that reading with no key and no record returns none and runs no statement.

        Args:
            database (Database): The open database of the test.
            statements (StatementCount): The counter of the statements the database receives.
        """
        repository = AuditRepository(database)
        await repository.create(an_entry(1))
        statements.reset()

        assert await repository.read() is None

        assert statements.count == 0

    async def test_a_list_without_a_query_gives_nothing_and_sends_no_statement(
        self, database: Database, statements: StatementCount
    ) -> None:
        """Check that listing with no query returns an empty list and runs no statement.

        Args:
            database (Database): The open database of the test.
            statements (StatementCount): The counter of the statements the database receives.
        """
        repository = AuditRepository(database)
        await repository.create(an_entry(1))
        statements.reset()

        assert await repository.list() == []

        assert statements.count == 0

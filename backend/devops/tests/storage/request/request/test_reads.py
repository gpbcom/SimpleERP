from __future__ import annotations

from pathlib import Path

from erp_devops.storage.bases.database import Database
from erp_devops.storage.request.exceptions import (
    SERequestIntakeRecordStorageError,
    SERequestIntakeRecordUnreadableError,
)
from erp_devops.storage.request.request import RequestRepository
from erp_models.configuration.platform.database import DatabaseConfig
from erp_models.ids.company_id import CompanyId
from erp_models.ids.record_id import RecordId
from tests.storage.request.request.helpers import EXAMPLES, PNG_BYTES, REGIONS, TEXT, a_record, store


class TestReads:
    """The tests of how ``RequestRepository`` reads one record."""

    def test_an_unreadable_refusal_is_a_storage_error(self) -> None:
        """Check that the unreadable error is a kind of the storage error of the intake record."""
        assert issubclass(SERequestIntakeRecordUnreadableError, SERequestIntakeRecordStorageError)

    async def test_the_text_the_examples_and_the_screenshot_bytes_are_kept_exactly(self, database: Database) -> None:
        """Check that the text, the examples, the screenshot bytes and its regions are read back exactly.

        Args:
            database (Database): The open database of the test.
        """
        repository = RequestRepository(database)
        await repository.create(a_record())

        loaded = await repository.read(RecordId(value="sub-1"))

        assert loaded is not None
        assert loaded.submission.request.text == TEXT
        assert loaded.submission.examples == EXAMPLES
        assert loaded.submission.screenshot is not None
        assert loaded.submission.screenshot.png_bytes == PNG_BYTES
        assert loaded.submission.screenshot.regions == REGIONS

    async def test_the_ids_are_read_back_typed(self, database: Database) -> None:
        """Check that the identifiers of a read record are typed, as a submission and a company.

        Args:
            database (Database): The open database of the test.
        """
        repository = RequestRepository(database)
        await repository.create(a_record())

        loaded = await repository.read(RecordId(value="sub-1"))

        assert loaded is not None
        assert loaded.submission.submission_id == RecordId(value="sub-1")
        assert loaded.submission.request.company == CompanyId(value="Acme")

    async def test_records_of_different_submissions_stay_apart(self, database: Database) -> None:
        """Check that two records created apart are each read back equal to the one created.

        Args:
            database (Database): The open database of the test.
        """
        repository = RequestRepository(database)
        first, second = a_record("sub-1", text="One."), a_record("sub-2", text="Two.")
        await repository.create(first)
        await repository.create(second)

        assert await repository.read(RecordId(value="sub-1")) == first
        assert await repository.read(RecordId(value="sub-2")) == second

    async def test_a_second_repository_on_the_database_reads_what_the_first_wrote(self, database: Database) -> None:
        """Check that a second repository on the same database reads what the first one wrote.

        Args:
            database (Database): The open database of the test.
        """
        record = a_record()
        await RequestRepository(database).create(record)

        assert await RequestRepository(database).read(RecordId(value="sub-1")) == record

    async def test_a_second_database_reads_what_the_first_wrote_after_it_closed(
        self, database: Database, database_config: DatabaseConfig, secrets_dir: Path
    ) -> None:
        """Check that a second database opened after the first one closed reads the record, with its progress.

        Args:
            database (Database): The open database of the test.
            database_config (DatabaseConfig): The configuration of the database.
            secrets_dir (Path): The folder of the database secrets.
        """
        record = a_record(feature=7, ticket=8, filed=True)
        await store(RequestRepository(database), record)
        await database.close()
        second = Database(database_config, secrets_dir)
        await second.open()

        try:
            loaded = await RequestRepository(second).read(RecordId(value="sub-1"))
        finally:
            await second.close()

        assert loaded == record
        assert loaded is not None
        assert (loaded.feature_number, loaded.ticket_number, loaded.ticket_id, loaded.filed) == (7, 8, 80, True)

    async def test_an_unknown_id_gives_none(self, database: Database) -> None:
        """Check that an unknown identifier reads as ``None``.

        Args:
            database (Database): The open database of the test.
        """
        assert await RequestRepository(database).read(RecordId(value="absent")) is None

    async def test_a_record_with_no_screenshot_is_read_without_one(self, database: Database) -> None:
        """Check that a record without a screenshot is read without one.

        Args:
            database (Database): The open database of the test.
        """
        repository = RequestRepository(database)
        await repository.create(a_record(with_screenshot=False))

        loaded = await repository.read(RecordId(value="sub-1"))

        assert loaded is not None
        assert loaded.submission.screenshot is None

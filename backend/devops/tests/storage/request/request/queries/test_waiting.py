from __future__ import annotations

from erp_devops.storage.bases.database import Database
from erp_devops.storage.request.internals.enums import RequestRecord
from erp_devops.storage.request.request import RequestRepository
from erp_models.ids.record_id import RecordId
from tests.storage.request.request.helpers import a_record, store


class TestWaiting:
    """The tests of the request that ``RequestRepository`` reports as waiting to be filed."""

    async def test_nothing_waits_in_an_empty_database(self, database: Database) -> None:
        """Check that an empty database has no waiting request.

        Args:
            database (Database): The open database of the test.
        """
        assert await RequestRepository(database).read(record=RequestRecord.WAITING) is None

    async def test_the_first_record_not_filed_yet_waits(self, database: Database) -> None:
        """Check that the waiting request is the first unfiled one by submission identifier, filed ones left out.

        Args:
            database (Database): The open database of the test.
        """
        repository = RequestRepository(database)
        await store(repository, a_record("sub-0001", filed=True))
        await store(repository, a_record("sub-0003", filed=False))
        await store(repository, a_record("sub-0002", filed=False))

        waiting = await repository.read(record=RequestRecord.WAITING)

        assert waiting is not None
        assert waiting.submission.submission_id == RecordId(value="sub-0002")

    async def test_a_security_report_that_waits_is_never_the_one_that_waits(self, database: Database) -> None:
        """Check that a waiting security report is skipped in favour of the next public request.

        Args:
            database (Database): The open database of the test.
        """
        repository = RequestRepository(database)
        await store(repository, a_record("sub-0001", security=True, filed=False))
        await store(repository, a_record("sub-0002", filed=False))

        waiting = await repository.read(record=RequestRecord.WAITING)

        assert waiting is not None
        assert waiting.submission.submission_id == RecordId(value="sub-0002")

    async def test_nothing_waits_when_every_record_is_filed_or_private(self, database: Database) -> None:
        """Check that there is no waiting request when every record is filed or is a security report.

        Args:
            database (Database): The open database of the test.
        """
        repository = RequestRepository(database)
        await store(repository, a_record("sub-0001", filed=True))
        await store(repository, a_record("sub-0002", security=True, filed=False))

        assert await repository.read(record=RequestRecord.WAITING) is None

    async def test_the_record_that_waits_comes_with_its_screenshot(self, database: Database) -> None:
        """Check that the waiting request is returned whole, screenshot included.

        Args:
            database (Database): The open database of the test.
        """
        repository = RequestRepository(database)
        record = a_record("sub-0001")
        await store(repository, record)

        assert await repository.read(record=RequestRecord.WAITING) == record

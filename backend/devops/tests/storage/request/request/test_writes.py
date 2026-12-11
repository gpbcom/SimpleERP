from __future__ import annotations

import asyncio

import pytest

from erp_devops.storage.bases.database import Database
from erp_devops.storage.request.exceptions import (
    SERequestIntakeRecordStorageError,
    SERequestIntakeRecordUnwritableError,
)
from erp_devops.storage.request.request import RequestRepository
from erp_models.ids.record_id import RecordId
from tests.storage.request.request.helpers import a_record


class TestWrites:
    """The tests of how ``RequestRepository`` creates and updates records."""

    def test_an_unwritable_refusal_is_a_storage_error(self) -> None:
        """Check that the unwritable error is a kind of the storage error of the intake record."""
        assert issubclass(SERequestIntakeRecordUnwritableError, SERequestIntakeRecordStorageError)

    async def test_a_created_record_is_returned_and_read_back_equal(self, database: Database) -> None:
        """Check that a created record is returned, and read back equal.

        Args:
            database (Database): The open database of the test.
        """
        repository = RequestRepository(database)
        record = a_record()

        created = await repository.create(record)

        assert created == record
        assert await repository.read(RecordId(value="sub-1")) == record

    async def test_a_submission_already_stored_is_returned_as_stored(self, database: Database) -> None:
        """Check that creating a submission that is already stored returns the stored record and keeps it.

        Args:
            database (Database): The open database of the test.
        """
        repository = RequestRepository(database)
        first = a_record(text="First text.")
        await repository.create(first)

        again = await repository.create(a_record(text="Second text.", examples=[], with_screenshot=False))

        assert again == first
        assert await repository.read(RecordId(value="sub-1")) == first

    async def test_an_update_changes_only_the_progress(self, database: Database) -> None:
        """Check that an update changes the progress of the record and keeps its text, examples and screenshot.

        Args:
            database (Database): The open database of the test.
        """
        repository = RequestRepository(database)
        first = a_record(text="First text.")
        await repository.create(first)
        second = a_record(text="Second text.", examples=[], with_screenshot=False, feature=7, filed=True)

        updated = await repository.update(RecordId(value="sub-1"), second)

        assert updated == first.model_copy(update={"feature_number": 7, "filed": True})
        assert await repository.read(RecordId(value="sub-1")) == updated

    async def test_a_step_already_stored_is_never_erased(self, database: Database) -> None:
        """Check that an update with no progress never erases the feature, ticket and ticket identifier stored.

        Args:
            database (Database): The open database of the test.
        """
        repository = RequestRepository(database)
        key = RecordId(value="sub-1")
        await repository.create(a_record())
        await repository.update(key, a_record(feature=7))
        await repository.update(key, a_record(ticket=8))

        await repository.update(key, a_record())

        stored = await repository.read(key)
        assert stored is not None
        assert (stored.feature_number, stored.ticket_number, stored.ticket_id) == (7, 8, 80)

    async def test_the_progress_of_a_record_is_read_back_whole(self, database: Database) -> None:
        """Check that the advisory identifier, the feature, the ticket and the filed flag are read back after updates.

        Args:
            database (Database): The open database of the test.
        """
        repository = RequestRepository(database)
        key = RecordId(value="sub-1")
        await repository.create(a_record(security=True))

        await repository.update(key, a_record(security=True).model_copy(update={"advisory_id": "GHSA-abcd-efgh-ijkl"}))
        await repository.update(key, a_record(security=True, feature=2, ticket=3, filed=True))

        stored = await repository.read(key)
        assert stored is not None
        assert (stored.advisory_id, stored.feature_number, stored.ticket_number, stored.filed) == (
            "GHSA-abcd-efgh-ijkl",
            2,
            3,
            True,
        )

    async def test_the_link_between_the_ticket_and_the_feature_is_kept(self, database: Database) -> None:
        """Check that the link between the ticket and the feature is read back as set.

        Args:
            database (Database): The open database of the test.
        """
        repository = RequestRepository(database)
        key = RecordId(value="sub-1")
        await repository.create(a_record())

        await repository.update(key, a_record(feature=5, ticket=6).model_copy(update={"sub_issue_linked": True}))

        stored = await repository.read(key)
        assert stored is not None
        assert stored.sub_issue_linked is True

    async def test_the_same_ticket_given_twice_is_stored_once(self, database: Database) -> None:
        """Check that giving the same ticket twice stores it once, with the later progress kept.

        Args:
            database (Database): The open database of the test.
        """
        repository = RequestRepository(database)
        key = RecordId(value="sub-1")
        await repository.create(a_record())

        await repository.update(key, a_record(ticket=8))
        await repository.update(key, a_record(ticket=8, filed=True))

        stored = await repository.read(key)
        assert stored is not None
        assert (stored.ticket_number, stored.filed) == (8, True)

    async def test_two_submissions_of_one_ticket_are_both_stored(self, database: Database) -> None:
        """Check that two submissions of one ticket are both stored with that ticket.

        Args:
            database (Database): The open database of the test.
        """
        repository = RequestRepository(database)
        for number in (1, 2):
            await repository.create(a_record(f"sub-{number}"))
            await repository.update(RecordId(value=f"sub-{number}"), a_record(f"sub-{number}", ticket=8))

        first = await repository.read(RecordId(value="sub-1"))
        second = await repository.read(RecordId(value="sub-2"))
        assert first is not None
        assert second is not None
        assert (first.ticket_number, second.ticket_number) == (8, 8)

    async def test_two_updates_at_once_lose_no_step(self, database: Database) -> None:
        """Check that three updates made at once all take effect.

        Args:
            database (Database): The open database of the test.
        """
        repository = RequestRepository(database)
        key = RecordId(value="sub-1")
        await repository.create(a_record())

        await asyncio.gather(
            repository.update(key, a_record(feature=7)),
            repository.update(key, a_record(ticket=8)),
            repository.update(key, a_record(filed=True)),
        )

        stored = await repository.read(key)
        assert stored is not None
        assert (stored.feature_number, stored.ticket_number, stored.filed) == (7, 8, True)

    async def test_an_update_of_an_unknown_submission_is_refused(self, database: Database) -> None:
        """Check that updating an unknown submission raises ``SERequestIntakeRecordUnwritableError``.

        Args:
            database (Database): The open database of the test.
        """
        with pytest.raises(SERequestIntakeRecordUnwritableError):
            await RequestRepository(database).update(RecordId(value="absent"), a_record("absent", feature=7))

    async def test_a_ticket_number_without_its_id_is_refused_and_nothing_changes(self, database: Database) -> None:
        """Check that a ticket number without its identifier is refused, and the stored record stays as it was.

        Args:
            database (Database): The open database of the test.
        """
        repository = RequestRepository(database)
        key = RecordId(value="sub-1")
        record = a_record()
        await repository.create(record)
        without_id = a_record(feature=7).model_copy(update={"ticket_number": 8, "ticket_id": None})

        with pytest.raises(SERequestIntakeRecordUnwritableError):
            await repository.update(key, without_id)

        assert await repository.read(key) == record

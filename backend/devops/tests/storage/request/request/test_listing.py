from __future__ import annotations

from typing import Dict, List

import pytest

from erp_devops.storage.bases.database import Database
from erp_devops.storage.request.internals.enums import RequestRecord
from erp_devops.storage.request.request import RequestRepository
from erp_models.ids.record_id import RecordId
from erp_models.paging.listing_counts import ListingCounts
from erp_models.paging.listing_query import ListingQuery
from erp_models.records.request.enums import RequestKind
from erp_models.records.request.intake.record import IntakeRecord
from erp_models.schema.requests.github.read.enums import ReadView
from tests.storage.request.request.helpers import a_record, store


class TestListing:
    """The tests of how ``RequestRepository`` lists and counts the records."""

    def ids(self, records: List[IntakeRecord]) -> List[str]:
        """List the submission identifiers of records, as text.

        Args:
            records (List[IntakeRecord]): The records to read.

        Returns:
            List[str]: The identifiers, in the order of the records.
        """
        return [str(record.submission.submission_id) for record in records]

    async def seed(self, requests: RequestRepository) -> None:
        """Create three requests of two companies and two kinds.

        Args:
            requests (RequestRepository): The request repository of the test.
        """
        await requests.create(a_record("sub-0001", kind=RequestKind.BUG, company="Acme"))
        await requests.create(a_record("sub-0002", kind=RequestKind.BUG, company="Beta"))
        await requests.create(a_record("sub-0003", kind=RequestKind.FEATURE, company="Acme"))

    async def test_an_empty_database_lists_nothing_and_counts_nothing(self, database: Database) -> None:
        """Check that an empty database lists no record and counts none, with empty facets.

        Args:
            database (Database): The open database of the test.
        """
        repository = RequestRepository(database)

        assert await repository.list(ListingQuery()) == []
        assert await repository.read(record=RequestRecord.COUNTS, listing=ListingQuery()) == ListingCounts(
            total=0, facets={"state": {}, "company": {}, "kind": {}}
        )

    async def test_every_record_is_listed_by_submission_id(self, database: Database) -> None:
        """Check that the records are listed by submission identifier, whatever the order they were created in.

        Args:
            database (Database): The open database of the test.
        """
        repository = RequestRepository(database)
        for submission_id in ("sub-0003", "sub-0001", "sub-0002"):
            await repository.create(a_record(submission_id, with_screenshot=False))

        listed = await repository.list(ListingQuery())

        assert self.ids(listed) == ["sub-0001", "sub-0002", "sub-0003"]
        assert listed[0] == a_record("sub-0001", with_screenshot=False)

    async def test_a_list_gives_no_screenshot_and_a_read_gives_it(self, database: Database) -> None:
        """Check that a listed record has no screenshot, and that a read record has one.

        Args:
            database (Database): The open database of the test.
        """
        repository = RequestRepository(database)
        await repository.create(a_record("sub-0001"))

        listed = await repository.list(ListingQuery())
        read = await repository.read(RecordId(value="sub-0001"))

        assert [record.submission.screenshot for record in listed] == [None]
        assert read is not None
        assert read.submission.screenshot is not None

    async def test_the_last_changed_record_comes_first_in_the_recently_changed_view(self, database: Database) -> None:
        """Check that the recently changed view lists the last updated record first, and the all view by identifier.

        Args:
            database (Database): The open database of the test.
        """
        repository = RequestRepository(database)
        for number in (1, 2, 3):
            await repository.create(a_record(f"sub-{number:04d}", with_screenshot=False))
        for number in (2, 3, 1):
            await repository.update(RecordId(value=f"sub-{number:04d}"), a_record(f"sub-{number:04d}", feature=number))

        recent = await repository.list(ListingQuery(view=ReadView.RECENTLY_CHANGED))
        everything = await repository.list(ListingQuery(view=ReadView.ALL))

        assert self.ids(recent) == ["sub-0001", "sub-0003", "sub-0002"]
        assert self.ids(everything) == ["sub-0001", "sub-0002", "sub-0003"]

    async def test_a_record_updated_again_is_listed_once(self, database: Database) -> None:
        """Check that a record updated twice is listed once, with both of its updates.

        Args:
            database (Database): The open database of the test.
        """
        repository = RequestRepository(database)
        await repository.create(a_record("sub-0001"))
        await repository.update(RecordId(value="sub-0001"), a_record("sub-0001", feature=4))
        await repository.update(RecordId(value="sub-0001"), a_record("sub-0001", ticket=5))

        listed = await repository.list(ListingQuery(view=ReadView.RECENTLY_CHANGED))

        assert self.ids(listed) == ["sub-0001"]
        assert (listed[0].feature_number, listed[0].ticket_number) == (4, 5)

    @pytest.mark.parametrize(
        ("filters", "expected"),
        [
            ({"company": "Acme"}, ["sub-0001", "sub-0003"]),
            ({"kind": "feature"}, ["sub-0003"]),
            ({"state": "Active"}, ["sub-0001", "sub-0002", "sub-0003"]),
            ({"state": "Closed"}, []),
            ({"state": "Closed", "company": "Acme"}, []),
            ({"company": "Acme", "kind": "bug"}, ["sub-0001"]),
        ],
    )
    async def test_each_filter_keeps_only_the_matching_records(
        self, database: Database, filters: Dict[str, str], expected: List[str]
    ) -> None:
        """Check that each filter keeps only the matching records.

        Args:
            database (Database): The open database of the test.
            filters (Dict[str, str]): The filters of the listing.
            expected (List[str]): The submission identifiers expected.
        """
        repository = RequestRepository(database)
        await self.seed(repository)

        listed = await repository.list(ListingQuery(filters=filters))

        assert self.ids(listed) == expected

    async def test_a_page_returns_only_its_rows(self, database: Database) -> None:
        """Check that a page returns only its rows, the short last page included, and nothing past the end.

        Args:
            database (Database): The open database of the test.
        """
        repository = RequestRepository(database)
        for number in range(1, 31):
            await repository.create(a_record(f"sub-{number:04d}", with_screenshot=False))

        first = await repository.list(ListingQuery(limit=10))
        third = await repository.list(ListingQuery(offset=20, limit=10))
        beyond = await repository.list(ListingQuery(offset=25, limit=10))
        past_the_end = await repository.list(ListingQuery(offset=30, limit=10))

        assert self.ids(first) == [f"sub-{number:04d}" for number in range(1, 11)]
        assert self.ids(third) == [f"sub-{number:04d}" for number in range(21, 31)]
        assert self.ids(beyond) == [f"sub-{number:04d}" for number in range(26, 31)]
        assert past_the_end == []

    async def test_the_pages_of_the_recently_changed_view_follow_one_another(self, database: Database) -> None:
        """Check that the pages of the recently changed view follow one another without a gap or an overlap.

        Args:
            database (Database): The open database of the test.
        """
        repository = RequestRepository(database)
        for number in range(1, 6):
            await repository.create(a_record(f"sub-{number:04d}", with_screenshot=False))
        for number in (4, 2, 5, 1, 3):
            await repository.update(RecordId(value=f"sub-{number:04d}"), a_record(f"sub-{number:04d}", feature=number))
        query = ListingQuery(view=ReadView.RECENTLY_CHANGED, limit=2)

        first = await repository.list(query)
        second = await repository.list(query.model_copy(update={"offset": 2}))
        third = await repository.list(query.model_copy(update={"offset": 4}))

        assert [self.ids(first), self.ids(second), self.ids(third)] == [
            ["sub-0003", "sub-0001"],
            ["sub-0005", "sub-0002"],
            ["sub-0004"],
        ]

    async def test_the_counts_cover_every_filtered_row_whatever_the_page(self, database: Database) -> None:
        """Check that the counts cover every row whatever the page asked for.

        Args:
            database (Database): The open database of the test.
        """
        repository = RequestRepository(database)
        await self.seed(repository)

        counts = await repository.read(record=RequestRecord.COUNTS, listing=ListingQuery(limit=1, offset=2))

        assert counts == ListingCounts(
            total=3,
            facets={"state": {"Active": 3}, "company": {"Acme": 2, "Beta": 1}, "kind": {"bug": 2, "feature": 1}},
        )

    async def test_the_counts_follow_the_filters(self, database: Database) -> None:
        """Check that the counts follow the filters.

        Args:
            database (Database): The open database of the test.
        """
        repository = RequestRepository(database)
        await self.seed(repository)

        counts = await repository.read(record=RequestRecord.COUNTS, listing=ListingQuery(filters={"kind": "bug"}))

        assert counts == ListingCounts(
            total=2, facets={"state": {"Active": 2}, "company": {"Acme": 1, "Beta": 1}, "kind": {"bug": 2}}
        )

    async def test_the_counts_of_a_state_that_is_not_active_are_empty(self, database: Database) -> None:
        """Check that a state that is not ``Active`` gives empty counts.

        Args:
            database (Database): The open database of the test.
        """
        repository = RequestRepository(database)
        await self.seed(repository)

        counts = await repository.read(record=RequestRecord.COUNTS, listing=ListingQuery(filters={"state": "Closed"}))

        assert counts == ListingCounts(total=0, facets={"state": {}, "company": {}, "kind": {}})

    async def test_a_record_updated_again_is_counted_once(self, database: Database) -> None:
        """Check that a record updated again is counted once.

        Args:
            database (Database): The open database of the test.
        """
        repository = RequestRepository(database)
        await store(repository, a_record("sub-0001", feature=4, ticket=5))
        await repository.update(RecordId(value="sub-0001"), a_record("sub-0001", ticket=5, filed=True))

        counts = await repository.read(record=RequestRecord.COUNTS, listing=ListingQuery())

        assert counts.total == 1

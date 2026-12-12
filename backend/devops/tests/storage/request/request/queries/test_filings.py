from __future__ import annotations

from erp_devops.storage.bases.database import Database
from erp_devops.storage.request.internals.enums import RequestRecord
from erp_devops.storage.request.request import RequestRepository
from erp_models.records.request.intake.filing import IntakeFiling
from tests.storage.request.request.helpers import a_record, store


class TestFilings:
    """The tests of the ticket and feature filings that ``RequestRepository`` lists."""

    async def seed(self, requests: RequestRepository) -> None:
        """Store five requests that share tickets and features, two of them security reports.

        Args:
            requests (RequestRepository): The request repository of the test.
        """
        await store(requests, a_record("sub-0001", feature=5, ticket=6))
        await store(requests, a_record("sub-0002", feature=7, ticket=8))
        await store(requests, a_record("sub-0003", feature=9, ticket=6))
        await store(requests, a_record("sub-0004", feature=20, ticket=6, security=True))
        await store(requests, a_record("sub-0005", feature=30, ticket=40, security=True))

    async def test_a_ticket_has_its_first_feature_and_the_reporters_that_are_no_security_report(
        self, database: Database
    ) -> None:
        """Check that a ticket is given with its first feature and its number of reporters, security reports left out.

        Args:
            database (Database): The open database of the test.
        """
        repository = RequestRepository(database)
        await self.seed(repository)

        filings = await repository.list(record=RequestRecord.TICKET_FILING, tickets=[6, 8])

        assert sorted(filings, key=lambda filing: filing.ticket or 0) == [
            IntakeFiling(ticket=6, feature=5, reporters=2),
            IntakeFiling(ticket=8, feature=7, reporters=1),
        ]

    async def test_a_ticket_nobody_filed_has_no_filing(self, database: Database) -> None:
        """Check that a ticket nobody filed, and an empty list of tickets, give no filing.

        Args:
            database (Database): The open database of the test.
        """
        repository = RequestRepository(database)
        await self.seed(repository)

        assert await repository.list(record=RequestRecord.TICKET_FILING, tickets=[99]) == []
        assert await repository.list(record=RequestRecord.TICKET_FILING, tickets=[]) == []

    async def test_only_the_tickets_asked_for_are_given(self, database: Database) -> None:
        """Check that only the tickets that are asked for are given.

        Args:
            database (Database): The open database of the test.
        """
        repository = RequestRepository(database)
        await self.seed(repository)

        filings = await repository.list(record=RequestRecord.TICKET_FILING, tickets=[8])

        assert filings == [IntakeFiling(ticket=8, feature=7, reporters=1)]

    async def test_a_feature_has_its_first_ticket(self, database: Database) -> None:
        """Check that each feature is given with the first ticket filed for it.

        Args:
            database (Database): The open database of the test.
        """
        repository = RequestRepository(database)
        await self.seed(repository)

        filings = await repository.list(record=RequestRecord.FEATURE_FILING, features=[5, 7, 9])

        assert sorted((filing.feature or 0, filing.ticket or 0) for filing in filings) == [(5, 6), (7, 8), (9, 6)]

    async def test_a_feature_nobody_filed_has_no_filing(self, database: Database) -> None:
        """Check that a feature nobody filed, and an empty list of features, give no filing.

        Args:
            database (Database): The open database of the test.
        """
        repository = RequestRepository(database)
        await self.seed(repository)

        assert await repository.list(record=RequestRecord.FEATURE_FILING, features=[99]) == []
        assert await repository.list(record=RequestRecord.FEATURE_FILING, features=[]) == []

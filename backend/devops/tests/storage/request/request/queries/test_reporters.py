from __future__ import annotations

from typing import List

from erp_devops.storage.bases.database import Database
from erp_devops.storage.request.internals.enums import RequestRecord
from erp_devops.storage.request.request import RequestRepository
from erp_models.ids.company_id import CompanyId
from erp_models.records.request.intake.record import IntakeRecord
from tests.storage.request.request.helpers import a_record, store


class TestReporters:
    """The tests of the reporters and the reported requests that ``RequestRepository`` reads."""

    def ids(self, records: List[IntakeRecord]) -> List[str]:
        """List the submission identifiers of records, as text.

        Args:
            records (List[IntakeRecord]): The records to read.

        Returns:
            List[str]: The identifiers, in the order of the records.
        """
        return [str(record.submission.submission_id) for record in records]

    async def seed(self, requests: RequestRepository) -> None:
        """Store five requests of two companies, one of them a security report.

        Args:
            requests (RequestRepository): The request repository of the test.
        """
        await store(requests, a_record("sub-0003", company="Acme", feature=9, ticket=6))
        await store(requests, a_record("sub-0001", company="Beta", feature=5, ticket=6))
        await store(requests, a_record("sub-0002", company="Acme", feature=7, ticket=6))
        await store(requests, a_record("sub-0004", company="Acme", feature=20, ticket=6, security=True))
        await store(requests, a_record("sub-0005", company="Acme", feature=11, ticket=8))

    async def test_the_reporters_of_a_ticket_are_its_public_submissions_by_submission_id(
        self, database: Database
    ) -> None:
        """Check that the reporters of a ticket are its public submissions, sorted by submission identifier.

        Args:
            database (Database): The open database of the test.
        """
        repository = RequestRepository(database)
        await self.seed(repository)

        reporters = await repository.list(record=RequestRecord.REPORTER, request=6)

        assert self.ids(reporters) == ["sub-0001", "sub-0002", "sub-0003"]

    async def test_a_ticket_nobody_reported_has_no_reporter(self, database: Database) -> None:
        """Check that a ticket nobody reported has no reporter.

        Args:
            database (Database): The open database of the test.
        """
        repository = RequestRepository(database)
        await self.seed(repository)

        assert await repository.list(record=RequestRecord.REPORTER, request=99) == []

    async def test_the_reported_request_is_the_first_public_submission_of_the_company(self, database: Database) -> None:
        """Check that the reported request of a company is its first public submission for the ticket.

        Args:
            database (Database): The open database of the test.
        """
        repository = RequestRepository(database)
        await self.seed(repository)

        reported = await repository.read(record=RequestRecord.REPORTED, request=6, company=CompanyId(value="Acme"))

        assert reported is not None
        assert self.ids([reported]) == ["sub-0002"]

    async def test_a_company_that_did_not_report_the_ticket_has_no_reported_request(self, database: Database) -> None:
        """Check that a company that did not report the ticket, and an unknown ticket, have no reported request.

        Args:
            database (Database): The open database of the test.
        """
        repository = RequestRepository(database)
        await self.seed(repository)

        assert await repository.read(record=RequestRecord.REPORTED, request=8, company=CompanyId(value="Beta")) is None
        assert await repository.read(record=RequestRecord.REPORTED, request=99, company=CompanyId(value="Acme")) is None

    async def test_a_security_report_is_never_a_reported_request(self, database: Database) -> None:
        """Check that a security report is neither a reported request nor a reporter.

        Args:
            database (Database): The open database of the test.
        """
        repository = RequestRepository(database)
        await store(repository, a_record("sub-0001", company="Acme", ticket=6, security=True))

        assert await repository.read(record=RequestRecord.REPORTED, request=6, company=CompanyId(value="Acme")) is None
        assert await repository.list(record=RequestRecord.REPORTER, request=6) == []

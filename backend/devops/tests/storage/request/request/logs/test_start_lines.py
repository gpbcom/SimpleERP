from __future__ import annotations

import logging

import pytest

from erp_devops.storage.bases.database import Database
from erp_devops.storage.request.internals.enums import RequestRecord
from erp_devops.storage.request.request import RequestRepository
from erp_models.exceptions.errors import SEOperationNotSupportedError
from erp_models.ids.company_id import CompanyId
from erp_models.ids.record_id import RecordId
from erp_models.paging.listing_query import ListingQuery
from tests.service.request.status.logs.log_reader import LogReader
from tests.storage.request.request.helpers import TEXT, a_record, store


class TestRequestRepositoryLogs:
    """The tests of the log lines that ``RequestRepository`` writes.

    Attributes:
        MODULE (str): The module whose logger writes the lines.
    """

    MODULE = "erp_devops.storage.request.request"

    @pytest.fixture
    def reader(self, caplog: pytest.LogCaptureFixture) -> LogReader:
        """Build a reader of the logs captured at the ``DEBUG`` level.

        Args:
            caplog (pytest.LogCaptureFixture): The captured logs of the test.

        Returns:
            LogReader: The reader of the captured logs.
        """
        caplog.set_level(logging.DEBUG)
        return LogReader(caplog)

    @pytest.mark.parametrize("operation", ["create", "read", "update", "delete", "list"])
    async def test_every_public_method_starts_with_an_info_line(
        self, database: Database, reader: LogReader, operation: str
    ) -> None:
        """Check that each of the five operations writes an ``INFO`` start line, even when refused.

        Args:
            database (Database): The open database of the test.
            reader (LogReader): The reader of the captured logs.
            operation (str): The operation called.
        """
        repository = RequestRepository(database)
        key = RecordId(value="sub-1")
        await store(repository, a_record(feature=5, ticket=6))
        reader.caplog.clear()

        match operation:
            case "create":
                await repository.create(a_record("sub-2"))
            case "read":
                await repository.read(key)
            case "update":
                await repository.update(key, a_record())
            case "delete":
                with pytest.raises(SEOperationNotSupportedError):
                    await repository.delete(key)
            case "list":
                await repository.list(ListingQuery())

        assert reader.starts(self.MODULE, operation)

    @pytest.mark.parametrize(
        ("operation", "record", "branch"),
        [
            ("read", RequestRecord.COUNTS, "counts"),
            ("read", RequestRecord.REPORTED, "reported"),
            ("read", RequestRecord.WAITING, "waiting"),
            ("list", RequestRecord.REPORTER, "reporter"),
            ("list", RequestRecord.TICKET_FILING, "ticket filing"),
            ("list", RequestRecord.FEATURE_FILING, "feature filing"),
        ],
    )
    async def test_every_record_branch_starts_with_an_info_line_and_logs_its_branch(
        self, database: Database, reader: LogReader, operation: str, record: RequestRecord, branch: str
    ) -> None:
        """Check that each branch writes the ``INFO`` start line first, then one ``INFO`` line naming the branch.

        Args:
            database (Database): The open database of the test.
            reader (LogReader): The reader of the captured logs.
            operation (str): The operation called.
            record (RequestRecord): The record asked for.
            branch (str): The words that the branch line holds.
        """
        repository = RequestRepository(database)
        await store(repository, a_record(feature=5, ticket=6))
        reader.caplog.clear()

        match record:
            case RequestRecord.COUNTS:
                await repository.read(record=record, listing=ListingQuery())
            case RequestRecord.REPORTED:
                await repository.read(record=record, request=6, company=CompanyId(value="Acme"))
            case RequestRecord.WAITING:
                await repository.read(record=record)
            case RequestRecord.REPORTER:
                await repository.list(record=record, request=6)
            case RequestRecord.TICKET_FILING:
                await repository.list(record=record, tickets=[6])
            case RequestRecord.FEATURE_FILING:
                await repository.list(record=record, features=[5])

        assert reader.starts(self.MODULE, operation)
        assert any(branch in line for line in reader.infos(self.MODULE))

    async def test_no_message_holds_the_text_of_a_request_its_company_or_its_reporter(
        self, database: Database, reader: LogReader
    ) -> None:
        """Check that no log message holds the text of a request, its company, its reporter or its submission.

        Args:
            database (Database): The open database of the test.
            reader (LogReader): The reader of the captured logs.
        """
        repository = RequestRepository(database)
        await store(repository, a_record(feature=5, ticket=6))
        await repository.read(RecordId(value="sub-1"))
        await repository.list(ListingQuery(filters={"company": "Acme"}))
        await repository.read(record=RequestRecord.COUNTS, listing=ListingQuery(filters={"company": "Acme"}))
        await repository.read(record=RequestRecord.REPORTED, request=6, company=CompanyId(value="Acme"))
        await repository.list(record=RequestRecord.REPORTER, request=6)
        await repository.read(record=RequestRecord.WAITING)

        everything = reader.everything()
        for private in (TEXT, "Acme", "Ada", "sub-1"):
            assert private not in everything

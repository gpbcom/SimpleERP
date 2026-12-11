from __future__ import annotations

import logging

import pytest

from erp_devops.storage.bases.database import Database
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

    @pytest.mark.parametrize(
        "operation",
        [
            "create",
            "read",
            "update",
            "delete",
            "list",
            "read_counts",
            "read_reported",
            "list_reporters",
            "read_waiting",
            "list_ticket_filings",
            "list_feature_filings",
        ],
    )
    async def test_every_public_method_starts_with_an_info_line(
        self, database: Database, reader: LogReader, operation: str
    ) -> None:
        """Check that each public method of the repository writes an ``INFO`` start line, even when refused.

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
            case "read_counts":
                await repository.read_counts(ListingQuery())
            case "read_reported":
                await repository.read_reported(6, CompanyId(value="Acme"))
            case "list_reporters":
                await repository.list_reporters(6)
            case "read_waiting":
                await repository.read_waiting()
            case "list_ticket_filings":
                await repository.list_ticket_filings([6])
            case "list_feature_filings":
                await repository.list_feature_filings([5])

        assert reader.starts(self.MODULE, operation)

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
        await repository.read_counts(ListingQuery(filters={"company": "Acme"}))
        await repository.read_reported(6, CompanyId(value="Acme"))
        await repository.list_reporters(6)
        await repository.read_waiting()

        everything = reader.everything()
        for private in (TEXT, "Acme", "Ada", "sub-1"):
            assert private not in everything

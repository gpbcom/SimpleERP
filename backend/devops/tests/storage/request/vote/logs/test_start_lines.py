from __future__ import annotations

import logging
from datetime import timedelta
from typing import Callable

import pytest

from erp_devops.storage.request.vote import RequestVoteRepository
from erp_models.base.no_payload import NoPayload
from erp_models.exceptions.errors import SEOperationNotSupportedError
from erp_models.ids.company_id import CompanyId
from erp_models.paging.listing_query import ListingQuery
from erp_models.records.request.vote.vote import RequestVote
from tests.service.request.status.logs.log_reader import LogReader
from tests.storage.request.vote.conftest import START


class TestRequestVoteRepositoryLogs:
    """The tests of the log lines that ``RequestVoteRepository`` writes.

    Attributes:
        MODULE (str): The module whose logger writes the lines.
    """

    MODULE = "erp_devops.storage.request.vote"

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
            "read_vote_count",
            "list_tallies",
            "list_lines",
            "read_line_counts",
            "read_dated_count",
        ],
    )
    async def test_every_public_method_starts_with_an_info_line(
        self,
        repository: RequestVoteRepository,
        a_vote: Callable[..., RequestVote],
        reader: LogReader,
        operation: str,
    ) -> None:
        """Check that each public method of the repository writes an ``INFO`` start line, even when it is refused.

        Args:
            repository (RequestVoteRepository): The vote repository of the test.
            a_vote (Callable[..., RequestVote]): The builder of request votes.
            reader (LogReader): The reader of the captured logs.
            operation (str): The operation called.
        """
        company = CompanyId(value="company-secret-1")
        key = (7, company)
        query = ListingQuery(company=company)
        reader.caplog.clear()

        match operation:
            case "create":
                await repository.create(a_vote())
            case "read":
                await repository.read(key)
            case "update":
                with pytest.raises(SEOperationNotSupportedError):
                    await repository.update(key, NoPayload())
            case "delete":
                with pytest.raises(SEOperationNotSupportedError):
                    await repository.delete(key)
            case "list":
                await repository.list(7)
            case "read_vote_count":
                await repository.read_vote_count(7)
            case "list_tallies":
                await repository.list_tallies([7], company)
            case "list_lines":
                await repository.list_lines(query)
            case "read_line_counts":
                await repository.read_line_counts(query)
            case "read_dated_count":
                await repository.read_dated_count(query, START, START + timedelta(days=1))

        assert reader.starts(self.MODULE, operation)

    async def test_no_message_holds_a_voting_company(
        self, repository: RequestVoteRepository, a_vote: Callable[..., RequestVote], reader: LogReader
    ) -> None:
        """Check that no log message holds the company that voted.

        Args:
            repository (RequestVoteRepository): The vote repository of the test.
            a_vote (Callable[..., RequestVote]): The builder of request votes.
            reader (LogReader): The reader of the captured logs.
        """
        company = CompanyId(value="company-secret-1")
        await repository.create(a_vote())
        await repository.read((7, company))
        await repository.list_lines(ListingQuery(company=company))
        await repository.list_tallies([7], company)

        assert "company-secret-1" not in reader.everything()

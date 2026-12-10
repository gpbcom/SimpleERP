from __future__ import annotations

import logging
from typing import Callable

import pytest

from erp_devops.storage.request.vote import RequestVoteRepository
from erp_models.base.no_payload import NoPayload
from erp_models.exceptions.errors import SEOperationNotSupportedError
from erp_models.ids.company_id import CompanyId
from erp_models.records.request.vote.vote import RequestVote
from tests.service.request.status.logs.log_reader import LogReader


class TestRequestVoteRepositoryLogs:
    MODULE = "erp_devops.storage.request.vote"

    @pytest.fixture
    def reader(self, caplog: pytest.LogCaptureFixture) -> LogReader:
        caplog.set_level(logging.DEBUG)
        return LogReader(caplog)

    @pytest.mark.parametrize("operation", ["create", "read", "update", "delete", "list", "list_lines"])
    async def test_every_public_method_starts_with_an_info_line(
        self,
        repository: RequestVoteRepository,
        a_vote: Callable[..., RequestVote],
        reader: LogReader,
        operation: str,
    ) -> None:
        company = CompanyId(value="company-secret-1")
        key = (7, company)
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
            case "list_lines":
                await repository.list_lines(company)

        assert reader.starts(self.MODULE, operation)

    async def test_no_message_holds_a_voting_company(
        self, repository: RequestVoteRepository, a_vote: Callable[..., RequestVote], reader: LogReader
    ) -> None:
        company = CompanyId(value="company-secret-1")
        await repository.create(a_vote())
        await repository.read((7, company))
        await repository.list_lines(company)

        assert "company-secret-1" not in reader.everything()

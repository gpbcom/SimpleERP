from __future__ import annotations

import logging

import pytest

from erp_devops.service.request.vote import RequestVoteService
from erp_models.base.no_payload import NoPayload
from erp_models.exceptions.errors import SEOperationNotSupportedError
from erp_models.ids.company_id import CompanyId
from erp_models.schema.requests.request.status.query import RequestStatusQuery
from erp_models.schema.requests.request.vote.casting import VoteCasting
from erp_models.schema.requests.request.vote.query import RequestVoteQuery
from tests.service.request.status.logs.log_reader import LogReader
from tests.service.request.vote.conftest import Decliner


class TestRequestVoteLogs:
    MODULE = "erp_devops.service.request.vote"
    VOTER = "Beta SA"

    @pytest.fixture
    def reader(self, caplog: pytest.LogCaptureFixture) -> LogReader:
        caplog.set_level(logging.DEBUG)
        return LogReader(caplog)

    @pytest.mark.parametrize("operation", ["create", "get", "update", "delete", "list", "list_company"])
    async def test_every_public_method_starts_with_an_info_line(
        self, service: RequestVoteService, decline: Decliner, reader: LogReader, operation: str
    ) -> None:
        voter = CompanyId(value=self.VOTER)
        await decline(101)
        await service.create(VoteCasting(request=101, company=voter))
        reader.caplog.clear()

        match operation:
            case "create":
                await service.create(VoteCasting(request=101, company=CompanyId(value="Gamma SA")))
            case "get":
                await service.get((101, voter))
            case "update":
                with pytest.raises(SEOperationNotSupportedError):
                    await service.update((101, voter), NoPayload())
            case "delete":
                await service.delete((101, voter))
            case "list":
                await service.list(RequestStatusQuery(company=voter))
            case "list_company":
                await service.list_company(RequestVoteQuery(company=voter))

        assert reader.starts(self.MODULE, operation)

    async def test_no_message_holds_a_voting_company_or_the_title_of_a_request(
        self, service: RequestVoteService, decline: Decliner, reader: LogReader
    ) -> None:
        voter = CompanyId(value=self.VOTER)
        await decline(101)
        await service.create(VoteCasting(request=101, company=voter))
        await service.list(RequestStatusQuery(company=voter))
        await service.list_company(RequestVoteQuery(company=voter))
        await service.delete((101, voter))

        everything = reader.everything()
        for private in (self.VOTER, "Acme SARL"):
            assert private not in everything

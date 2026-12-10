from __future__ import annotations

import logging

import pytest

from erp_devops.service.request.request import RequestService
from erp_models.base.no_payload import NoPayload
from erp_models.exceptions.errors import SEOperationNotSupportedError
from erp_models.ids.record_id import RecordId
from erp_models.records.request.reach import Reach
from erp_models.records.request.triage.enums import Severity, TriageStage
from erp_models.records.request.triage.triage import Triage
from erp_models.schema.requests.request.request.filter import RequestFilter
from erp_models.schema.requests.request.request.triage_creation import TriageCreation
from tests.service.request.request.helpers import BUG_TEXT, COMPANY, a_submission
from tests.service.request.status.logs.log_reader import LogReader


class TestRequestLogs:
    MODULE = "erp_devops.service.request.request"

    @pytest.fixture
    def reader(self, caplog: pytest.LogCaptureFixture) -> LogReader:
        caplog.set_level(logging.DEBUG)
        return LogReader(caplog)

    async def triage(self, service: RequestService) -> Triage:
        return await service.create_triage(TriageCreation(ticket=313, severity=Severity.CRITICAL, priority=1))

    @pytest.mark.parametrize(
        "operation",
        [
            "create",
            "create_triage",
            "get",
            "list",
            "update",
            "delete",
            "rank",
            "check",
            "flag_late",
            "acknowledge",
            "resolve",
        ],
    )
    async def test_every_public_method_starts_with_an_info_line(
        self, service: RequestService, reader: LogReader, operation: str
    ) -> None:
        triage = await self.triage(service)
        reference = RecordId(value="sub-0001")
        reader.caplog.clear()

        match operation:
            case "create":
                await service.create(a_submission(company_sectors=["SC09"]))
            case "create_triage":
                await self.triage(service)
            case "get":
                await service.get(reference)
            case "list":
                await service.list(RequestFilter())
            case "update":
                with pytest.raises(SEOperationNotSupportedError):
                    await service.update(reference, NoPayload())
            case "delete":
                with pytest.raises(SEOperationNotSupportedError):
                    await service.delete(reference)
            case "rank":
                service.rank({1: Reach(companies=1, users=1, votes=1)})
            case "check":
                service.check(triage)
            case "flag_late":
                service.flag_late([triage])
            case "acknowledge":
                service.acknowledge(triage)
            case "resolve":
                service.resolve(service.acknowledge(triage))

        assert reader.starts(self.MODULE, operation)

    @pytest.mark.parametrize("severity", list(Severity), ids=lambda severity: severity.value)
    async def test_a_triage_logs_one_info_line_naming_its_severity(
        self, service: RequestService, reader: LogReader, severity: Severity
    ) -> None:
        await service.create_triage(TriageCreation(ticket=1, severity=severity, priority=1))

        assert any(severity.value in line for line in reader.infos(self.MODULE))

    @pytest.mark.parametrize("stage", [TriageStage.TRIAGED, TriageStage.ACKNOWLEDGED], ids=lambda stage: stage.value)
    async def test_a_check_logs_one_info_line_naming_the_stage(
        self, service: RequestService, reader: LogReader, stage: TriageStage
    ) -> None:
        triage = await self.triage(service)
        if stage == TriageStage.ACKNOWLEDGED:
            triage = service.acknowledge(triage)
        reader.caplog.clear()

        service.check(triage)

        assert any(stage.value in line for line in reader.infos(self.MODULE))

    async def test_no_message_holds_the_company_or_the_text_of_a_request(
        self, service: RequestService, reader: LogReader
    ) -> None:
        await service.create(a_submission(company_sectors=["SC09"]))
        await service.get(RecordId(value="sub-0001"))
        await service.list(RequestFilter())

        everything = reader.everything()
        for private in (COMPANY, BUG_TEXT, "Jean Dupont", "sub-0001"):
            assert private not in everything

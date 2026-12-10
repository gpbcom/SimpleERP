from __future__ import annotations

import logging
from typing import Awaitable, Callable, Dict, List, Union

import pytest
from pydantic import JsonValue

from erp_devops.service.copy.copy import CopyService
from erp_devops.service.copy.exceptions import SECopyReadRefusedError
from erp_devops.service.copy.masker import Masker
from erp_devops.service.jobs.copy_refresh_job import CopyRefreshJob
from erp_devops.service.platform.utils.guard import HealthDataGuard
from erp_devops.storage.copy.company_source import CompanySourceRepository
from erp_devops.storage.copy.copy import CopyRepository
from erp_models.base.no_payload import NoPayload
from erp_models.configuration.copy.copies import CopiesConfig
from erp_models.exceptions.errors import SEOperationNotSupportedError
from erp_models.ids.company_id import CompanyId
from erp_models.ids.record_id import RecordId
from erp_models.paging.list_page import ListPage

RUN = RecordId(value="R-1")
COMPANY = CompanyId(value="C-laptop-seeded")
TOOLS = ["copy_status", "copy_logs", "copy_events", "copy_metrics", "copy_browse"]


class TestCopyServiceLogs:
    def own(self, caplog: pytest.LogCaptureFixture) -> List[logging.LogRecord]:
        return [record for record in caplog.records if record.name.startswith("erp_devops")]

    def assert_starts(self, caplog: pytest.LogCaptureFixture) -> None:
        first = self.own(caplog)[0]
        assert first.levelno == logging.INFO
        assert first.getMessage().startswith("Start ")

    def test_the_refresh_factory_starts_with_an_info_start_line(
        self, copies: CopyRepository, masker: Masker, caplog: pytest.LogCaptureFixture
    ) -> None:
        service = CopyService(CopiesConfig(), copies, masker=masker)
        caplog.clear()
        with caplog.at_level(logging.DEBUG):
            service.refresh_factory(RUN, COMPANY)
        self.assert_starts(caplog)

    async def ready_service(
        self, copies: CopyRepository, sources: CompanySourceRepository, guard: HealthDataGuard, masker: Masker
    ) -> CopyService:
        job = CopyRefreshJob(run_id=RUN, company_id=COMPANY, copies=copies, sources=sources, guard=guard, masker=masker)
        await job.execute()
        return CopyService(CopiesConfig(), copies, masker=masker)

    @pytest.mark.parametrize("operation", ["create", "update", "delete", "list"])
    async def test_an_unsupported_operation_logs_its_start_line_then_is_refused(
        self, copies: CopyRepository, masker: Masker, caplog: pytest.LogCaptureFixture, operation: str
    ) -> None:
        service = CopyService(CopiesConfig(), copies, masker=masker)
        calls: Dict[str, Callable[[], Awaitable[Union[JsonValue, ListPage]]]] = {
            "create": lambda: service.create(NoPayload()),
            "update": lambda: service.update(RUN, NoPayload()),
            "delete": lambda: service.delete(RUN),
            "list": lambda: service.list(NoPayload()),
        }
        caplog.clear()
        with caplog.at_level(logging.DEBUG), pytest.raises(SEOperationNotSupportedError):
            await calls[operation]()
        self.assert_starts(caplog)

    async def test_copy_of_starts_with_an_info_start_line(
        self,
        copies: CopyRepository,
        sources: CompanySourceRepository,
        guard: HealthDataGuard,
        masker: Masker,
        caplog: pytest.LogCaptureFixture,
    ) -> None:
        service = await self.ready_service(copies, sources, guard, masker)
        caplog.clear()
        with caplog.at_level(logging.DEBUG):
            await service.copy_of(RUN)
        self.assert_starts(caplog)

    @pytest.mark.parametrize("tool", TOOLS)
    async def test_get_starts_with_a_start_line_and_each_tool_branch_logs_an_info_line_naming_it(
        self,
        tool: str,
        copies: CopyRepository,
        sources: CompanySourceRepository,
        guard: HealthDataGuard,
        masker: Masker,
        caplog: pytest.LogCaptureFixture,
    ) -> None:
        service = await self.ready_service(copies, sources, guard, masker)
        caplog.clear()
        with caplog.at_level(logging.DEBUG):
            await service.get(RUN, tool, COMPANY)
        self.assert_starts(caplog)
        naming = [
            record for record in self.own(caplog)[1:] if record.levelno == logging.INFO and tool in record.getMessage()
        ]
        assert len(naming) >= 1

    async def test_a_refused_get_still_starts_with_an_info_start_line(
        self,
        copies: CopyRepository,
        sources: CompanySourceRepository,
        guard: HealthDataGuard,
        masker: Masker,
        caplog: pytest.LogCaptureFixture,
    ) -> None:
        service = await self.ready_service(copies, sources, guard, masker)
        caplog.clear()
        with caplog.at_level(logging.DEBUG), pytest.raises(SECopyReadRefusedError):
            await service.get(RUN, "exec", COMPANY)
        self.assert_starts(caplog)

    @pytest.mark.parametrize("tool", [*TOOLS, "exec"])
    async def test_no_message_holds_a_company_or_a_value_read_from_a_copy(
        self,
        tool: str,
        copies: CopyRepository,
        sources: CompanySourceRepository,
        guard: HealthDataGuard,
        masker: Masker,
        caplog: pytest.LogCaptureFixture,
        personal_values: List[str],
    ) -> None:
        service = await self.ready_service(copies, sources, guard, masker)
        caplog.clear()
        page = "customers" if tool == "copy_browse" else None
        with caplog.at_level(logging.DEBUG):
            if tool == "exec":
                with pytest.raises(SECopyReadRefusedError):
                    await service.get(RUN, tool, COMPANY, page)
            else:
                await service.get(RUN, tool, COMPANY, page)
        text = " ".join(record.getMessage() for record in self.own(caplog))
        for value in [*personal_values, "C-laptop-seeded", "INV-42", "CU-1"]:
            assert value not in text

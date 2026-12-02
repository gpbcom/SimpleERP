from __future__ import annotations

import json
from typing import List

import pytest

from erp_devops.models.copies.enums import ReadOutcome
from erp_devops.service.copies.copy_read_service import CopyReadService
from erp_devops.service.copies.copy_refresh_job import CopyRefreshJob
from erp_devops.service.copies.exceptions import SECopyNotFoundError, SECopyReadRefusedError


class TestCopyReadService:
    def assert_clean(self, answer: object, personal_values: List[str]) -> None:
        text = json.dumps(answer)
        for value in personal_values:
            assert value not in text

    async def test_copy_of_an_unknown_run_is_refused(self, copies, masker) -> None:
        with pytest.raises(SECopyNotFoundError):
            await CopyReadService(copies, masker).copy_of("R-none")

    async def refresh(self, run_id, company_id, copies, guard, masker) -> None:
        job = CopyRefreshJob(
            run_id=run_id,
            company_id=company_id,
            copies=copies,
            guard=guard,
            masker=masker,
        )
        await job.execute()

    async def ready_service(self, copies, guard, masker) -> CopyReadService:
        await self.refresh("R-1", "C-laptop-seeded", copies, guard, masker)
        return CopyReadService(copies, masker)

    async def test_copy_of_returns_the_copy_of_a_run(self, copies, guard, masker) -> None:
        service = await self.ready_service(copies, guard, masker)
        assert (await service.copy_of("R-1")).company_id == "C-laptop-seeded"

    async def test_the_status_names_the_run_the_company_and_the_state(
        self, copies, guard, masker, personal_values
    ) -> None:
        service = await self.ready_service(copies, guard, masker)
        answer = service.read("R-1", "copy_status", "C-laptop-seeded")
        assert isinstance(answer, dict)
        assert answer["run_id"] == "R-1"
        assert answer["company_id"] == "C-laptop-seeded"
        assert answer["state"] == "ready"
        assert "refreshed_at" in answer
        self.assert_clean(answer, personal_values)

    async def test_the_logs_are_served_masked(self, copies, guard, masker, personal_values) -> None:
        service = await self.ready_service(copies, guard, masker)
        answer = service.read("R-1", "copy_logs", "C-laptop-seeded")
        assert isinstance(answer, list)
        assert len(answer) == 2
        assert "INV-42" in json.dumps(answer)
        self.assert_clean(answer, personal_values)

    async def test_the_events_are_served_masked(self, copies, guard, masker, personal_values) -> None:
        service = await self.ready_service(copies, guard, masker)
        answer = service.read("R-1", "copy_events", "C-laptop-seeded")
        assert isinstance(answer, list)
        assert len(answer) == 1
        assert "invoice.failed" in json.dumps(answer)
        self.assert_clean(answer, personal_values)

    async def test_the_metrics_are_served(self, copies, guard, masker) -> None:
        service = await self.ready_service(copies, guard, masker)
        answer = service.read("R-1", "copy_metrics", "C-laptop-seeded")
        assert isinstance(answer, dict)
        assert answer["error_rate"] == 0.02
        assert answer["http_requests_per_minute"] == 12.0

    async def test_browsing_without_a_page_lists_the_record_kinds(self, copies, guard, masker) -> None:
        service = await self.ready_service(copies, guard, masker)
        answer = service.read("R-1", "copy_browse", "C-laptop-seeded")
        assert isinstance(answer, list)
        assert sorted(answer) == ["customers", "users"]

    async def test_browsing_a_record_kind_lists_its_records_masked(
        self, copies, guard, masker, personal_values
    ) -> None:
        service = await self.ready_service(copies, guard, masker)
        answer = service.read("R-1", "copy_browse", "C-laptop-seeded", "customers")
        assert isinstance(answer, list)
        assert len(answer) == 1
        assert "CU-1" in json.dumps(answer)
        assert "1250.5" in json.dumps(answer)
        self.assert_clean(answer, personal_values)

    async def test_a_served_read_is_audited_once(self, copies, guard, masker) -> None:
        service = await self.ready_service(copies, guard, masker)
        service.read("R-1", "copy_logs", "C-laptop-seeded")
        reads = copies.reads("R-1")
        assert len(reads) == 1
        assert reads[0].outcome == ReadOutcome.SERVED
        assert reads[0].tool == "copy_logs"
        assert reads[0].company_id == "C-laptop-seeded"

    @pytest.mark.parametrize("tool", ["write_record", "delete_copy", "exec", "something_else"])
    async def test_a_write_or_unknown_tool_is_refused_and_audited(self, tool: str, copies, guard, masker) -> None:
        service = await self.ready_service(copies, guard, masker)
        with pytest.raises(SECopyReadRefusedError):
            service.read("R-1", tool, "C-laptop-seeded")
        reads = copies.reads("R-1")
        assert len(reads) == 1
        assert reads[0].outcome == ReadOutcome.REFUSED
        assert reads[0].tool == tool
        assert reads[0].reason

    async def test_a_run_without_a_copy_is_refused_and_audited(self, copies, masker) -> None:
        service = CopyReadService(copies, masker)
        with pytest.raises(SECopyReadRefusedError):
            service.read("R-none", "copy_logs", "C-laptop-seeded")
        reads = copies.reads("R-none")
        assert len(reads) == 1
        assert reads[0].outcome == ReadOutcome.REFUSED
        assert reads[0].reason

    async def test_a_copy_held_for_a_person_is_refused_and_audited(self, copies, guard, masker) -> None:
        await self.refresh("R-2", "C-laptop-health", copies, guard, masker)
        service = CopyReadService(copies, masker)
        with pytest.raises(SECopyReadRefusedError):
            service.read("R-2", "copy_logs", "C-laptop-health")
        reads = copies.reads("R-2")
        assert len(reads) == 1
        assert reads[0].outcome == ReadOutcome.REFUSED

    async def test_another_companys_data_is_refused_and_audited(self, copies, guard, masker) -> None:
        service = await self.ready_service(copies, guard, masker)
        with pytest.raises(SECopyReadRefusedError):
            service.read("R-1", "copy_logs", "C-other")
        reads = copies.reads("R-1")
        assert len(reads) == 1
        assert reads[0].outcome == ReadOutcome.REFUSED
        assert reads[0].reason

    async def test_a_page_that_is_not_a_record_kind_is_refused_and_audited(self, copies, guard, masker) -> None:
        service = await self.ready_service(copies, guard, masker)
        with pytest.raises(SECopyReadRefusedError):
            service.read("R-1", "copy_browse", "C-laptop-seeded", "metrics")
        reads = copies.reads("R-1")
        assert len(reads) == 1
        assert reads[0].outcome == ReadOutcome.REFUSED

    async def test_every_read_is_audited_in_order(self, copies, guard, masker) -> None:
        service = await self.ready_service(copies, guard, masker)
        service.read("R-1", "copy_status", "C-laptop-seeded")
        with pytest.raises(SECopyReadRefusedError):
            service.read("R-1", "exec", "C-laptop-seeded")
        service.read("R-1", "copy_metrics", "C-laptop-seeded")
        outcomes = [read.outcome for read in copies.reads("R-1")]
        assert outcomes == [ReadOutcome.SERVED, ReadOutcome.REFUSED, ReadOutcome.SERVED]

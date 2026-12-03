from __future__ import annotations

import json
from typing import List

import pytest
from pydantic import JsonValue

from erp_devops.models.copies.enums import ReadOutcome
from erp_devops.service.copy.exceptions.copy_errors import SECopyNotFoundError, SECopyReadRefusedError
from erp_devops.service.copy_read.copy_read import CopyReadService
from erp_devops.service.health_data_guard.health_data_guard import HealthDataGuard
from erp_devops.service.jobs.copy_refresh_job import CopyRefreshJob
from erp_devops.service.masker.masker import Masker
from erp_devops.storage.company_source.company_source import CompanySourceRepository
from erp_devops.storage.copy.copy import CopyRepository
from erp_devops.storage.copy_read.copy_read import CopyReadRepository


class TestCopyReadService:
    def assert_clean(self, answer: JsonValue, personal_values: List[str]) -> None:
        text = json.dumps(answer)
        for value in personal_values:
            assert value not in text

    async def test_copy_of_an_unknown_run_is_refused(
        self, copies: CopyRepository, reads: CopyReadRepository, masker: Masker
    ) -> None:
        with pytest.raises(SECopyNotFoundError):
            await CopyReadService(copies, reads, masker).copy_of("R-none")

    async def refresh(
        self,
        run_id: str,
        company_id: str,
        copies: CopyRepository,
        sources: CompanySourceRepository,
        guard: HealthDataGuard,
        masker: Masker,
    ) -> None:
        job = CopyRefreshJob(
            run_id=run_id,
            company_id=company_id,
            copies=copies,
            sources=sources,
            guard=guard,
            masker=masker,
        )
        await job.execute()

    async def ready_service(
        self,
        copies: CopyRepository,
        sources: CompanySourceRepository,
        reads: CopyReadRepository,
        guard: HealthDataGuard,
        masker: Masker,
    ) -> CopyReadService:
        await self.refresh("R-1", "C-laptop-seeded", copies, sources, guard, masker)
        return CopyReadService(copies, reads, masker)

    async def test_copy_of_returns_the_copy_of_a_run(
        self,
        copies: CopyRepository,
        sources: CompanySourceRepository,
        reads: CopyReadRepository,
        guard: HealthDataGuard,
        masker: Masker,
    ) -> None:
        service = await self.ready_service(copies, sources, reads, guard, masker)
        assert (await service.copy_of("R-1")).company_id == "C-laptop-seeded"

    async def test_the_status_names_the_run_the_company_and_the_state(
        self,
        copies: CopyRepository,
        sources: CompanySourceRepository,
        reads: CopyReadRepository,
        guard: HealthDataGuard,
        masker: Masker,
        personal_values: List[str],
    ) -> None:
        service = await self.ready_service(copies, sources, reads, guard, masker)
        answer = await service.get("R-1", "copy_status", "C-laptop-seeded")
        assert isinstance(answer, dict)
        assert answer["run_id"] == "R-1"
        assert answer["company_id"] == "C-laptop-seeded"
        assert answer["state"] == "ready"
        assert "refreshed_at" in answer
        self.assert_clean(answer, personal_values)

    async def test_the_logs_are_served_masked(
        self,
        copies: CopyRepository,
        sources: CompanySourceRepository,
        reads: CopyReadRepository,
        guard: HealthDataGuard,
        masker: Masker,
        personal_values: List[str],
    ) -> None:
        service = await self.ready_service(copies, sources, reads, guard, masker)
        answer = await service.get("R-1", "copy_logs", "C-laptop-seeded")
        assert isinstance(answer, list)
        assert len(answer) == 2
        assert "INV-42" in json.dumps(answer)
        self.assert_clean(answer, personal_values)

    async def test_the_events_are_served_masked(
        self,
        copies: CopyRepository,
        sources: CompanySourceRepository,
        reads: CopyReadRepository,
        guard: HealthDataGuard,
        masker: Masker,
        personal_values: List[str],
    ) -> None:
        service = await self.ready_service(copies, sources, reads, guard, masker)
        answer = await service.get("R-1", "copy_events", "C-laptop-seeded")
        assert isinstance(answer, list)
        assert len(answer) == 1
        assert "invoice.failed" in json.dumps(answer)
        self.assert_clean(answer, personal_values)

    async def test_the_metrics_are_served(
        self,
        copies: CopyRepository,
        sources: CompanySourceRepository,
        reads: CopyReadRepository,
        guard: HealthDataGuard,
        masker: Masker,
    ) -> None:
        service = await self.ready_service(copies, sources, reads, guard, masker)
        answer = await service.get("R-1", "copy_metrics", "C-laptop-seeded")
        assert isinstance(answer, dict)
        assert answer["error_rate"] == 0.02
        assert answer["http_requests_per_minute"] == 12.0

    async def test_browsing_without_a_page_lists_the_record_kinds(
        self,
        copies: CopyRepository,
        sources: CompanySourceRepository,
        reads: CopyReadRepository,
        guard: HealthDataGuard,
        masker: Masker,
    ) -> None:
        service = await self.ready_service(copies, sources, reads, guard, masker)
        answer = await service.get("R-1", "copy_browse", "C-laptop-seeded")
        assert isinstance(answer, list)
        assert sorted(answer) == ["customers", "users"]

    async def test_browsing_a_record_kind_lists_its_records_masked(
        self,
        copies: CopyRepository,
        sources: CompanySourceRepository,
        reads: CopyReadRepository,
        guard: HealthDataGuard,
        masker: Masker,
        personal_values: List[str],
    ) -> None:
        service = await self.ready_service(copies, sources, reads, guard, masker)
        answer = await service.get("R-1", "copy_browse", "C-laptop-seeded", "customers")
        assert isinstance(answer, list)
        assert len(answer) == 1
        assert "CU-1" in json.dumps(answer)
        assert "1250.5" in json.dumps(answer)
        self.assert_clean(answer, personal_values)

    async def test_a_served_read_is_audited_once(
        self,
        copies: CopyRepository,
        sources: CompanySourceRepository,
        reads: CopyReadRepository,
        guard: HealthDataGuard,
        masker: Masker,
    ) -> None:
        service = await self.ready_service(copies, sources, reads, guard, masker)
        await service.get("R-1", "copy_logs", "C-laptop-seeded")
        recorded = await reads.list("R-1")
        assert len(recorded) == 1
        assert recorded[0].outcome == ReadOutcome.SERVED
        assert recorded[0].tool == "copy_logs"
        assert recorded[0].company_id == "C-laptop-seeded"

    @pytest.mark.parametrize("tool", ["write_record", "delete_copy", "exec", "something_else"])
    async def test_a_write_or_unknown_tool_is_refused_and_audited(
        self,
        tool: str,
        copies: CopyRepository,
        sources: CompanySourceRepository,
        reads: CopyReadRepository,
        guard: HealthDataGuard,
        masker: Masker,
    ) -> None:
        service = await self.ready_service(copies, sources, reads, guard, masker)
        with pytest.raises(SECopyReadRefusedError):
            await service.get("R-1", tool, "C-laptop-seeded")
        recorded = await reads.list("R-1")
        assert len(recorded) == 1
        assert recorded[0].outcome == ReadOutcome.REFUSED
        assert recorded[0].tool == tool
        assert recorded[0].reason

    async def test_a_run_without_a_copy_is_refused_and_audited(
        self, copies: CopyRepository, reads: CopyReadRepository, masker: Masker
    ) -> None:
        service = CopyReadService(copies, reads, masker)
        with pytest.raises(SECopyReadRefusedError):
            await service.get("R-none", "copy_logs", "C-laptop-seeded")
        recorded = await reads.list("R-none")
        assert len(recorded) == 1
        assert recorded[0].outcome == ReadOutcome.REFUSED
        assert recorded[0].reason

    async def test_a_copy_held_for_a_person_is_refused_and_audited(
        self,
        copies: CopyRepository,
        sources: CompanySourceRepository,
        reads: CopyReadRepository,
        guard: HealthDataGuard,
        masker: Masker,
    ) -> None:
        await self.refresh("R-2", "C-laptop-health", copies, sources, guard, masker)
        service = CopyReadService(copies, reads, masker)
        with pytest.raises(SECopyReadRefusedError):
            await service.get("R-2", "copy_logs", "C-laptop-health")
        recorded = await reads.list("R-2")
        assert len(recorded) == 1
        assert recorded[0].outcome == ReadOutcome.REFUSED

    async def test_another_companys_data_is_refused_and_audited(
        self,
        copies: CopyRepository,
        sources: CompanySourceRepository,
        reads: CopyReadRepository,
        guard: HealthDataGuard,
        masker: Masker,
    ) -> None:
        service = await self.ready_service(copies, sources, reads, guard, masker)
        with pytest.raises(SECopyReadRefusedError):
            await service.get("R-1", "copy_logs", "C-other")
        recorded = await reads.list("R-1")
        assert len(recorded) == 1
        assert recorded[0].outcome == ReadOutcome.REFUSED
        assert recorded[0].reason

    async def test_a_page_that_is_not_a_record_kind_is_refused_and_audited(
        self,
        copies: CopyRepository,
        sources: CompanySourceRepository,
        reads: CopyReadRepository,
        guard: HealthDataGuard,
        masker: Masker,
    ) -> None:
        service = await self.ready_service(copies, sources, reads, guard, masker)
        with pytest.raises(SECopyReadRefusedError):
            await service.get("R-1", "copy_browse", "C-laptop-seeded", "metrics")
        recorded = await reads.list("R-1")
        assert len(recorded) == 1
        assert recorded[0].outcome == ReadOutcome.REFUSED

    async def test_every_read_is_audited_in_order(
        self,
        copies: CopyRepository,
        sources: CompanySourceRepository,
        reads: CopyReadRepository,
        guard: HealthDataGuard,
        masker: Masker,
    ) -> None:
        service = await self.ready_service(copies, sources, reads, guard, masker)
        await service.get("R-1", "copy_status", "C-laptop-seeded")
        with pytest.raises(SECopyReadRefusedError):
            await service.get("R-1", "exec", "C-laptop-seeded")
        await service.get("R-1", "copy_metrics", "C-laptop-seeded")
        outcomes = [read.outcome for read in await reads.list("R-1")]
        assert outcomes == [ReadOutcome.SERVED, ReadOutcome.REFUSED, ReadOutcome.SERVED]

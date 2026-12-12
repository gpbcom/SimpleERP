from __future__ import annotations

import json
from typing import List, Optional

import pytest
from pydantic import JsonValue

from erp_devops.service.copy.copy import CopyService
from erp_devops.service.copy.exceptions import SECopyNotFoundError, SECopyReadRefusedError
from erp_devops.service.copy.masker import Masker
from erp_devops.service.jobs.copy_refresh_job import CopyRefreshJob
from erp_devops.service.platform.utils.guard import HealthDataGuard
from erp_devops.storage.bases.database import Database
from erp_devops.storage.copy.company_source import CompanySourceRepository
from erp_devops.storage.copy.copy import CopyRepository
from erp_devops.storage.copy.internals.enums import CopyRecord
from erp_models.configuration.copy.copies import CopiesConfig
from erp_models.ids.company_id import CompanyId
from erp_models.ids.record_id import RecordId
from erp_models.records.copy.enums import ReadOutcome
from tests.service.copy.copy.tracking_copies import TrackingCopies


class TestCopyService:
    """The tests of how ``CopyService`` reads, serves and audits the masked copy of a run."""

    def assert_clean(self, answer: JsonValue, personal_values: List[str]) -> None:
        """Assert that none of the personal values appears in the serialised answer.

        Args:
            answer (JsonValue): The answer of the service.
            personal_values (List[str]): The personal values of the seeded company.
        """
        text = json.dumps(answer)
        for value in personal_values:
            assert value not in text

    async def test_copy_of_an_unknown_run_is_refused(self, copies: CopyRepository, masker: Masker) -> None:
        """Check that ``copy_of`` raises ``SECopyNotFoundError`` for a run without a copy.

        Args:
            copies (CopyRepository): The copy repository of the test.
            masker (Masker): The masker of the test.
        """
        service = CopyService(CopiesConfig(), copies.database, copy_repository=copies, masker=masker)
        with pytest.raises(SECopyNotFoundError):
            await service.copy_of(RecordId(value="R-none"))

    async def refresh(
        self,
        run_id: RecordId,
        company_id: CompanyId,
        copies: CopyRepository,
        sources: CompanySourceRepository,
        guard: HealthDataGuard,
        masker: Masker,
    ) -> None:
        """Refresh the copy of a run for a company with a refresh job.

        Args:
            run_id (RecordId): The run to refresh.
            company_id (CompanyId): The company whose records are copied.
            copies (CopyRepository): The copy repository of the test.
            sources (CompanySourceRepository): The company sources of the test.
            guard (HealthDataGuard): The health data guard of the test.
            masker (Masker): The masker of the test.
        """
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
        guard: HealthDataGuard,
        masker: Masker,
    ) -> CopyService:
        """Build a copy service after the copy of run ``R-1`` for the seeded company is refreshed.

        Args:
            copies (CopyRepository): The copy repository of the test.
            sources (CompanySourceRepository): The company sources of the test.
            guard (HealthDataGuard): The health data guard of the test.
            masker (Masker): The masker of the test.

        Returns:
            CopyService: A service on the repository that holds the copy.
        """
        await self.refresh(RecordId(value="R-1"), CompanyId(value="C-laptop-seeded"), copies, sources, guard, masker)
        return CopyService(CopiesConfig(), copies.database, copy_repository=copies, masker=masker)

    async def test_copy_of_returns_the_copy_of_a_run(
        self,
        copies: CopyRepository,
        sources: CompanySourceRepository,
        guard: HealthDataGuard,
        masker: Masker,
    ) -> None:
        """Check that ``copy_of`` returns the copy of a refreshed run, with its company.

        Args:
            copies (CopyRepository): The copy repository of the test.
            sources (CompanySourceRepository): The company sources of the test.
            guard (HealthDataGuard): The health data guard of the test.
            masker (Masker): The masker of the test.
        """
        service = await self.ready_service(copies, sources, guard, masker)
        assert (await service.copy_of(RecordId(value="R-1"))).company_id == CompanyId(value="C-laptop-seeded")

    async def test_the_status_names_the_run_the_company_and_the_state(
        self,
        copies: CopyRepository,
        sources: CompanySourceRepository,
        guard: HealthDataGuard,
        masker: Masker,
        personal_values: List[str],
    ) -> None:
        """Check that the status answer names the run, the company and the ``ready`` state, and holds no personal value.

        Args:
            copies (CopyRepository): The copy repository of the test.
            sources (CompanySourceRepository): The company sources of the test.
            guard (HealthDataGuard): The health data guard of the test.
            masker (Masker): The masker of the test.
            personal_values (List[str]): The personal values of the seeded company.
        """
        service = await self.ready_service(copies, sources, guard, masker)
        answer = await service.get(RecordId(value="R-1"), "copy_status", CompanyId(value="C-laptop-seeded"))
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
        guard: HealthDataGuard,
        masker: Masker,
        personal_values: List[str],
    ) -> None:
        """Check that the logs answer has two lines, keeps the invoice reference and holds no personal value.

        Args:
            copies (CopyRepository): The copy repository of the test.
            sources (CompanySourceRepository): The company sources of the test.
            guard (HealthDataGuard): The health data guard of the test.
            masker (Masker): The masker of the test.
            personal_values (List[str]): The personal values of the seeded company.
        """
        service = await self.ready_service(copies, sources, guard, masker)
        answer = await service.get(RecordId(value="R-1"), "copy_logs", CompanyId(value="C-laptop-seeded"))
        assert isinstance(answer, list)
        assert len(answer) == 2
        assert "INV-42" in json.dumps(answer)
        self.assert_clean(answer, personal_values)

    async def test_the_events_are_served_masked(
        self,
        copies: CopyRepository,
        sources: CompanySourceRepository,
        guard: HealthDataGuard,
        masker: Masker,
        personal_values: List[str],
    ) -> None:
        """Check that the events answer has one event, keeps its name and holds no personal value.

        Args:
            copies (CopyRepository): The copy repository of the test.
            sources (CompanySourceRepository): The company sources of the test.
            guard (HealthDataGuard): The health data guard of the test.
            masker (Masker): The masker of the test.
            personal_values (List[str]): The personal values of the seeded company.
        """
        service = await self.ready_service(copies, sources, guard, masker)
        answer = await service.get(RecordId(value="R-1"), "copy_events", CompanyId(value="C-laptop-seeded"))
        assert isinstance(answer, list)
        assert len(answer) == 1
        assert "invoice.failed" in json.dumps(answer)
        self.assert_clean(answer, personal_values)

    async def test_the_metrics_are_served(
        self,
        copies: CopyRepository,
        sources: CompanySourceRepository,
        guard: HealthDataGuard,
        masker: Masker,
    ) -> None:
        """Check that the metrics answer gives the error rate and the request rate of the seeded copy.

        Args:
            copies (CopyRepository): The copy repository of the test.
            sources (CompanySourceRepository): The company sources of the test.
            guard (HealthDataGuard): The health data guard of the test.
            masker (Masker): The masker of the test.
        """
        service = await self.ready_service(copies, sources, guard, masker)
        answer = await service.get(RecordId(value="R-1"), "copy_metrics", CompanyId(value="C-laptop-seeded"))
        assert isinstance(answer, dict)
        assert answer["error_rate"] == 0.02
        assert answer["http_requests_per_minute"] == 12.0

    async def test_browsing_without_a_page_lists_the_record_kinds(
        self,
        copies: CopyRepository,
        sources: CompanySourceRepository,
        guard: HealthDataGuard,
        masker: Masker,
    ) -> None:
        """Check that browsing without a page lists the ``customers`` and ``users`` record kinds.

        Args:
            copies (CopyRepository): The copy repository of the test.
            sources (CompanySourceRepository): The company sources of the test.
            guard (HealthDataGuard): The health data guard of the test.
            masker (Masker): The masker of the test.
        """
        service = await self.ready_service(copies, sources, guard, masker)
        answer = await service.get(RecordId(value="R-1"), "copy_browse", CompanyId(value="C-laptop-seeded"))
        assert isinstance(answer, list)
        assert sorted(answer) == ["customers", "users"]

    async def test_browsing_a_record_kind_lists_its_records_masked(
        self,
        copies: CopyRepository,
        sources: CompanySourceRepository,
        guard: HealthDataGuard,
        masker: Masker,
        personal_values: List[str],
    ) -> None:
        """Check that browsing ``customers`` returns its one record, with its amount kept and no personal value.

        Args:
            copies (CopyRepository): The copy repository of the test.
            sources (CompanySourceRepository): The company sources of the test.
            guard (HealthDataGuard): The health data guard of the test.
            masker (Masker): The masker of the test.
            personal_values (List[str]): The personal values of the seeded company.
        """
        service = await self.ready_service(copies, sources, guard, masker)
        answer = await service.get(
            RecordId(value="R-1"), "copy_browse", CompanyId(value="C-laptop-seeded"), "customers"
        )
        assert isinstance(answer, list)
        assert len(answer) == 1
        assert "CU-1" in json.dumps(answer)
        assert "1250.5" in json.dumps(answer)
        self.assert_clean(answer, personal_values)

    async def test_a_served_read_is_audited_once(
        self,
        copies: CopyRepository,
        sources: CompanySourceRepository,
        guard: HealthDataGuard,
        masker: Masker,
    ) -> None:
        """Check that one served read leaves one audited read with the ``SERVED`` outcome, its tool and its company.

        Args:
            copies (CopyRepository): The copy repository of the test.
            sources (CompanySourceRepository): The company sources of the test.
            guard (HealthDataGuard): The health data guard of the test.
            masker (Masker): The masker of the test.
        """
        service = await self.ready_service(copies, sources, guard, masker)
        await service.get(RecordId(value="R-1"), "copy_logs", CompanyId(value="C-laptop-seeded"))
        recorded = await copies.list(record=CopyRecord.READ, run_id=RecordId(value="R-1"))
        assert len(recorded) == 1
        assert recorded[0].outcome == ReadOutcome.SERVED
        assert recorded[0].tool == "copy_logs"
        assert recorded[0].company_id == CompanyId(value="C-laptop-seeded")

    @pytest.mark.parametrize("tool", ["write_record", "delete_copy", "exec", "something_else"])
    async def test_a_write_or_unknown_tool_is_refused_and_audited(
        self,
        tool: str,
        copies: CopyRepository,
        sources: CompanySourceRepository,
        guard: HealthDataGuard,
        masker: Masker,
    ) -> None:
        """Check that a write, delete, shell or unknown tool is refused and audited with a reason.

        Args:
            tool (str): The tool called.
            copies (CopyRepository): The copy repository of the test.
            sources (CompanySourceRepository): The company sources of the test.
            guard (HealthDataGuard): The health data guard of the test.
            masker (Masker): The masker of the test.
        """
        service = await self.ready_service(copies, sources, guard, masker)
        with pytest.raises(SECopyReadRefusedError):
            await service.get(RecordId(value="R-1"), tool, CompanyId(value="C-laptop-seeded"))
        recorded = await copies.list(record=CopyRecord.READ, run_id=RecordId(value="R-1"))
        assert len(recorded) == 1
        assert recorded[0].outcome == ReadOutcome.REFUSED
        assert recorded[0].tool == tool
        assert recorded[0].reason

    async def test_a_run_without_a_copy_is_refused_and_audited(self, copies: CopyRepository, masker: Masker) -> None:
        """Check that reading a run without a copy is refused and leaves one audited ``REFUSED`` read with a reason.

        Args:
            copies (CopyRepository): The copy repository of the test.
            masker (Masker): The masker of the test.
        """
        service = CopyService(CopiesConfig(), copies.database, copy_repository=copies, masker=masker)
        with pytest.raises(SECopyReadRefusedError):
            await service.get(RecordId(value="R-none"), "copy_logs", CompanyId(value="C-laptop-seeded"))
        recorded = await copies.list(record=CopyRecord.READ, run_id=RecordId(value="R-none"))
        assert len(recorded) == 1
        assert recorded[0].outcome == ReadOutcome.REFUSED
        assert recorded[0].reason

    async def test_a_copy_held_for_a_person_is_refused_and_audited(
        self,
        copies: CopyRepository,
        sources: CompanySourceRepository,
        guard: HealthDataGuard,
        masker: Masker,
    ) -> None:
        """Check that the copy of a health company is refused on read and leaves one audited ``REFUSED`` read.

        Args:
            copies (CopyRepository): The copy repository of the test.
            sources (CompanySourceRepository): The company sources of the test.
            guard (HealthDataGuard): The health data guard of the test.
            masker (Masker): The masker of the test.
        """
        await self.refresh(RecordId(value="R-2"), CompanyId(value="C-laptop-health"), copies, sources, guard, masker)
        service = CopyService(CopiesConfig(), copies.database, copy_repository=copies, masker=masker)
        with pytest.raises(SECopyReadRefusedError):
            await service.get(RecordId(value="R-2"), "copy_logs", CompanyId(value="C-laptop-health"))
        recorded = await copies.list(record=CopyRecord.READ, run_id=RecordId(value="R-2"))
        assert len(recorded) == 1
        assert recorded[0].outcome == ReadOutcome.REFUSED

    async def test_another_companys_data_is_refused_and_audited(
        self,
        copies: CopyRepository,
        sources: CompanySourceRepository,
        guard: HealthDataGuard,
        masker: Masker,
    ) -> None:
        """Check that reading with another company is refused and leaves one audited ``REFUSED`` read with a reason.

        Args:
            copies (CopyRepository): The copy repository of the test.
            sources (CompanySourceRepository): The company sources of the test.
            guard (HealthDataGuard): The health data guard of the test.
            masker (Masker): The masker of the test.
        """
        service = await self.ready_service(copies, sources, guard, masker)
        with pytest.raises(SECopyReadRefusedError):
            await service.get(RecordId(value="R-1"), "copy_logs", CompanyId(value="C-other"))
        recorded = await copies.list(record=CopyRecord.READ, run_id=RecordId(value="R-1"))
        assert len(recorded) == 1
        assert recorded[0].outcome == ReadOutcome.REFUSED
        assert recorded[0].reason

    async def test_a_page_that_is_not_a_record_kind_is_refused_and_audited(
        self,
        copies: CopyRepository,
        sources: CompanySourceRepository,
        guard: HealthDataGuard,
        masker: Masker,
    ) -> None:
        """Check that browsing a page that is not a record kind is refused and leaves one audited ``REFUSED`` read.

        Args:
            copies (CopyRepository): The copy repository of the test.
            sources (CompanySourceRepository): The company sources of the test.
            guard (HealthDataGuard): The health data guard of the test.
            masker (Masker): The masker of the test.
        """
        service = await self.ready_service(copies, sources, guard, masker)
        with pytest.raises(SECopyReadRefusedError):
            await service.get(RecordId(value="R-1"), "copy_browse", CompanyId(value="C-laptop-seeded"), "metrics")
        recorded = await copies.list(record=CopyRecord.READ, run_id=RecordId(value="R-1"))
        assert len(recorded) == 1
        assert recorded[0].outcome == ReadOutcome.REFUSED

    async def test_every_read_is_audited_in_order(
        self,
        copies: CopyRepository,
        sources: CompanySourceRepository,
        guard: HealthDataGuard,
        masker: Masker,
    ) -> None:
        """Check that a served, a refused and a served read are audited in that order.

        Args:
            copies (CopyRepository): The copy repository of the test.
            sources (CompanySourceRepository): The company sources of the test.
            guard (HealthDataGuard): The health data guard of the test.
            masker (Masker): The masker of the test.
        """
        service = await self.ready_service(copies, sources, guard, masker)
        await service.get(RecordId(value="R-1"), "copy_status", CompanyId(value="C-laptop-seeded"))
        with pytest.raises(SECopyReadRefusedError):
            await service.get(RecordId(value="R-1"), "exec", CompanyId(value="C-laptop-seeded"))
        await service.get(RecordId(value="R-1"), "copy_metrics", CompanyId(value="C-laptop-seeded"))
        outcomes = [read.outcome for read in await copies.list(record=CopyRecord.READ, run_id=RecordId(value="R-1"))]
        assert outcomes == [ReadOutcome.SERVED, ReadOutcome.REFUSED, ReadOutcome.SERVED]

    @pytest.mark.parametrize(
        ("tool", "page"),
        [
            ("copy_status", None),
            ("copy_logs", None),
            ("copy_events", None),
            ("copy_metrics", None),
            ("copy_browse", None),
            ("copy_browse", "customers"),
        ],
    )
    async def test_a_tool_reads_only_its_part_of_the_copy(
        self,
        tool: str,
        page: Optional[str],
        database: Database,
        sources: CompanySourceRepository,
        guard: HealthDataGuard,
        masker: Masker,
    ) -> None:
        """Check that each tool reads the copy through ``read_part`` only, and not through ``read``.

        Args:
            tool (str): The tool called.
            page (Optional[str]): The page browsed, if any.
            database (Database): The open database of the test.
            sources (CompanySourceRepository): The company sources of the test.
            guard (HealthDataGuard): The health data guard of the test.
            masker (Masker): The masker of the test.
        """
        tracking = TrackingCopies(database)
        service = await self.ready_service(tracking, sources, guard, masker)
        tracking.calls.clear()

        await service.get(RecordId(value="R-1"), tool, CompanyId(value="C-laptop-seeded"), page)

        assert tracking.calls == ["read_part"]

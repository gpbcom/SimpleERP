from __future__ import annotations

from typing import List

import pytest

from erp_devops.service.copy.exceptions.copy_errors import SECopyRefreshFailedError, SECopyRunBoundToAnotherCompanyError
from erp_devops.service.copy.masker import Masker
from erp_devops.service.jobs.copy_refresh_job import CopyRefreshJob
from erp_devops.service.platform.utils.guard import HealthDataGuard
from erp_devops.storage.copy.company_source import CompanySourceRepository
from erp_devops.storage.copy.copy import CopyRepository
from erp_models.ids.company_id import CompanyId
from erp_models.ids.record_id import RecordId
from erp_models.schema.responses.copy.enums import CopyState


class TestCopyRefreshJob:
    """The tests of the job that refreshes the copy of one company for one run."""

    def job(
        self,
        run_id: str,
        company_id: str,
        copies: CopyRepository,
        sources: CompanySourceRepository,
        guard: HealthDataGuard,
        masker: Masker,
    ) -> CopyRefreshJob:
        """Build the job that refreshes one company for one run.

        Args:
            run_id (str): The identifier of the run.
            company_id (str): The identifier of the company.
            copies (CopyRepository): The repository of the copies.
            sources (CompanySourceRepository): The repository of the company sources.
            guard (HealthDataGuard): The guard that keeps companies with health data out of the copies.
            masker (Masker): The masker of the personal values.

        Returns:
            CopyRefreshJob: The job, not yet run.
        """
        return CopyRefreshJob(
            run_id=RecordId(value=run_id),
            company_id=CompanyId(value=company_id),
            copies=copies,
            sources=sources,
            guard=guard,
            masker=masker,
        )

    async def test_an_allowed_company_gets_a_ready_copy(
        self, copies: CopyRepository, sources: CompanySourceRepository, guard: HealthDataGuard, masker: Masker
    ) -> None:
        """Check that the job of an allowed company ends with a ready copy of that run and company.

        Args:
            copies (CopyRepository): The repository of the copies.
            sources (CompanySourceRepository): The repository of the company sources.
            guard (HealthDataGuard): The guard that keeps companies with health data out of the copies.
            masker (Masker): The masker of the personal values.
        """
        job = self.job("R-1", "C-laptop-seeded", copies, sources, guard, masker)
        await job.execute()
        assert job.state == CopyState.READY
        assert job.copy is not None
        assert job.copy.run_id == RecordId(value="R-1")
        assert job.copy.company_id == CompanyId(value="C-laptop-seeded")

    async def test_the_ready_copy_is_saved_for_the_run(
        self, copies: CopyRepository, sources: CompanySourceRepository, guard: HealthDataGuard, masker: Masker
    ) -> None:
        """Check that the ready copy is saved in the repository under the run.

        Args:
            copies (CopyRepository): The repository of the copies.
            sources (CompanySourceRepository): The repository of the company sources.
            guard (HealthDataGuard): The guard that keeps companies with health data out of the copies.
            masker (Masker): The masker of the personal values.
        """
        await self.job("R-1", "C-laptop-seeded", copies, sources, guard, masker).execute()
        saved = await copies.read(RecordId(value="R-1"))
        assert saved is not None
        assert saved.state == CopyState.READY

    async def test_the_refresh_time_carries_a_timezone(
        self, copies: CopyRepository, sources: CompanySourceRepository, guard: HealthDataGuard, masker: Masker
    ) -> None:
        """Check that the refresh time of the copy carries a time zone.

        Args:
            copies (CopyRepository): The repository of the copies.
            sources (CompanySourceRepository): The repository of the company sources.
            guard (HealthDataGuard): The guard that keeps companies with health data out of the copies.
            masker (Masker): The masker of the personal values.
        """
        job = self.job("R-1", "C-laptop-seeded", copies, sources, guard, masker)
        await job.execute()
        assert job.copy is not None
        assert job.copy.refreshed_at.tzinfo is not None

    async def test_the_saved_copy_is_masked(
        self,
        copies: CopyRepository,
        sources: CompanySourceRepository,
        guard: HealthDataGuard,
        masker: Masker,
        personal_values: List[str],
    ) -> None:
        """Check that the saved copy holds no personal value and still holds the identifiers that are not personal.

        Args:
            copies (CopyRepository): The repository of the copies.
            sources (CompanySourceRepository): The repository of the company sources.
            guard (HealthDataGuard): The guard that keeps companies with health data out of the copies.
            masker (Masker): The masker of the personal values.
            personal_values (List[str]): The personal values of the seeded company.
        """
        await self.job("R-1", "C-laptop-seeded", copies, sources, guard, masker).execute()
        saved = await copies.read(RecordId(value="R-1"))
        assert saved is not None
        text = saved.model_dump_json()
        for value in personal_values:
            assert value not in text
        assert "CU-1" in text
        assert "INV-42" in text

    @pytest.mark.parametrize("company_id", ["C-laptop-health", "C-laptop-unknown"])
    async def test_a_company_out_of_reach_is_held_for_a_person(
        self,
        company_id: str,
        copies: CopyRepository,
        sources: CompanySourceRepository,
        guard: HealthDataGuard,
        masker: Masker,
    ) -> None:
        """Check that a company with health data or an unknown one is held for a person, with an empty copy.

        Args:
            company_id (str): The identifier of the company.
            copies (CopyRepository): The repository of the copies.
            sources (CompanySourceRepository): The repository of the company sources.
            guard (HealthDataGuard): The guard that keeps companies with health data out of the copies.
            masker (Masker): The masker of the personal values.
        """
        job = self.job("R-2", company_id, copies, sources, guard, masker)
        await job.execute()
        assert job.state == CopyState.HELD_FOR_PERSON
        saved = await copies.read(RecordId(value="R-2"))
        assert saved is not None
        assert saved.state == CopyState.HELD_FOR_PERSON
        assert saved.records == {}
        assert saved.logs == []
        assert saved.events == []
        assert saved.metrics == {}

    @pytest.mark.parametrize("company_id", ["C-laptop-health", "C-laptop-unknown"])
    async def test_a_held_record_holds_no_value_of_the_company(
        self,
        company_id: str,
        copies: CopyRepository,
        sources: CompanySourceRepository,
        guard: HealthDataGuard,
        masker: Masker,
    ) -> None:
        """Check that a held copy holds no value of the company, whether its data is health data or unknown.

        Args:
            company_id (str): The identifier of the company.
            copies (CopyRepository): The repository of the copies.
            sources (CompanySourceRepository): The repository of the company sources.
            guard (HealthDataGuard): The guard that keeps companies with health data out of the copies.
            masker (Masker): The masker of the personal values.
        """
        await self.job("R-2", company_id, copies, sources, guard, masker).execute()
        saved = await copies.read(RecordId(value="R-2"))
        assert saved is not None
        text = saved.model_dump_json()
        for value in ("Luc Bernard", "luc.bernard@example.fr", "Anne Petit", "PA-1", "CU-9"):
            assert value not in text
        assert saved.state == CopyState.HELD_FOR_PERSON

    async def test_an_unknown_company_fails_and_is_recorded(
        self, copies: CopyRepository, sources: CompanySourceRepository, guard: HealthDataGuard, masker: Masker
    ) -> None:
        """Check that a company that does not exist fails the job and the failure is saved on the copy.

        Args:
            copies (CopyRepository): The repository of the copies.
            sources (CompanySourceRepository): The repository of the company sources.
            guard (HealthDataGuard): The guard that keeps companies with health data out of the copies.
            masker (Masker): The masker of the personal values.
        """
        job = self.job("R-3", "C-nowhere", copies, sources, guard, masker)
        with pytest.raises(SECopyRefreshFailedError):
            await job.execute()
        saved = await copies.read(RecordId(value="R-3"))
        assert saved is not None
        assert saved.state == CopyState.FAILED

    async def test_refreshing_the_same_run_again_for_the_same_company_replaces_the_copy(
        self, copies: CopyRepository, sources: CompanySourceRepository, guard: HealthDataGuard, masker: Masker
    ) -> None:
        """Check that a second refresh of the same run for the same company ends with a ready copy.

        Args:
            copies (CopyRepository): The repository of the copies.
            sources (CompanySourceRepository): The repository of the company sources.
            guard (HealthDataGuard): The guard that keeps companies with health data out of the copies.
            masker (Masker): The masker of the personal values.
        """
        await self.job("R-4", "C-laptop-seeded", copies, sources, guard, masker).execute()
        job = self.job("R-4", "C-laptop-seeded", copies, sources, guard, masker)
        await job.execute()
        assert job.state == CopyState.READY

    async def test_a_run_cannot_be_moved_onto_another_company(
        self, copies: CopyRepository, sources: CompanySourceRepository, guard: HealthDataGuard, masker: Masker
    ) -> None:
        """Check that a run cannot be moved onto another company, and its first copy stays untouched.

        Args:
            copies (CopyRepository): The repository of the copies.
            sources (CompanySourceRepository): The repository of the company sources.
            guard (HealthDataGuard): The guard that keeps companies with health data out of the copies.
            masker (Masker): The masker of the personal values.
        """
        await self.job("R-4", "C-laptop-seeded", copies, sources, guard, masker).execute()
        with pytest.raises(SECopyRunBoundToAnotherCompanyError):
            await self.job("R-4", "C-laptop-health", copies, sources, guard, masker).execute()
        saved = await copies.read(RecordId(value="R-4"))
        assert saved is not None
        assert saved.state == CopyState.READY
        assert saved.company_id == CompanyId(value="C-laptop-seeded")

from __future__ import annotations

from erp_devops.service.copy.masker import Masker
from erp_devops.service.factories.copy_refresh_job import CopyRefreshJobFactory
from erp_devops.service.jobs.copy_refresh_job import CopyRefreshJob
from erp_devops.service.platform.utils.guard import HealthDataGuard
from erp_devops.storage.copy.company_source import CompanySourceRepository
from erp_devops.storage.copy.copy import CopyRepository
from erp_models.ids.company_id import CompanyId
from erp_models.ids.record_id import RecordId
from erp_models.schema.responses.copy.enums import CopyState


class TestCopyRefreshJobFactory:
    """The tests of the factory of the job that refreshes the copy of a company."""

    def factory(
        self, copies: CopyRepository, sources: CompanySourceRepository, guard: HealthDataGuard, masker: Masker
    ) -> CopyRefreshJobFactory:
        """Build the factory for the run ``R-1`` and the company ``C-laptop-seeded``.

        Args:
            copies (CopyRepository): The repository of the copies of the test database.
            sources (CompanySourceRepository): The repository of the company sources.
            guard (HealthDataGuard): The guard of the health data.
            masker (Masker): The masker of the copied values.

        Returns:
            CopyRefreshJobFactory: The factory of the test.
        """
        return CopyRefreshJobFactory(
            run_id=RecordId(value="R-1"),
            company_id=CompanyId(value="C-laptop-seeded"),
            copies=copies,
            sources=sources,
            guard=guard,
            masker=masker,
        )

    def test_create_returns_a_refresh_job(
        self, copies: CopyRepository, sources: CompanySourceRepository, guard: HealthDataGuard, masker: Masker
    ) -> None:
        """Check that the factory creates a ``CopyRefreshJob``.
        Args:
            copies (CopyRepository): The repository of the copies of the test database.
            sources (CompanySourceRepository): The repository of the company sources.
            guard (HealthDataGuard): The guard of the health data.
            masker (Masker): The masker of the copied values.
        """
        assert isinstance(self.factory(copies, sources, guard, masker).create(), CopyRefreshJob)

    def test_create_returns_a_new_job_at_each_call(
        self, copies: CopyRepository, sources: CompanySourceRepository, guard: HealthDataGuard, masker: Masker
    ) -> None:
        """Check that two calls of ``create`` give two different jobs.
        Args:
            copies (CopyRepository): The repository of the copies of the test database.
            sources (CompanySourceRepository): The repository of the company sources.
            guard (HealthDataGuard): The guard of the health data.
            masker (Masker): The masker of the copied values.
        """
        factory = self.factory(copies, sources, guard, masker)
        assert factory.create() is not factory.create()

    async def test_create_does_not_refresh_anything(
        self, copies: CopyRepository, sources: CompanySourceRepository, guard: HealthDataGuard, masker: Masker
    ) -> None:
        """Check that creating the job does not save any copy of the run.
        Args:
            copies (CopyRepository): The repository of the copies of the test database.
            sources (CompanySourceRepository): The repository of the company sources.
            guard (HealthDataGuard): The guard of the health data.
            masker (Masker): The masker of the copied values.
        """
        self.factory(copies, sources, guard, masker).create()
        assert await copies.read(RecordId(value="R-1")) is None

    async def test_the_job_it_builds_refreshes_the_copy_of_its_run(
        self, copies: CopyRepository, sources: CompanySourceRepository, guard: HealthDataGuard, masker: Masker
    ) -> None:
        """Check that executing the job leaves the copy ``READY`` and saved for the company of the run.
        Args:
            copies (CopyRepository): The repository of the copies of the test database.
            sources (CompanySourceRepository): The repository of the company sources.
            guard (HealthDataGuard): The guard of the health data.
            masker (Masker): The masker of the copied values.
        """
        job = self.factory(copies, sources, guard, masker).create()
        await job.execute()
        assert job.state == CopyState.READY
        saved = await copies.read(RecordId(value="R-1"))
        assert saved is not None
        assert saved.company_id == CompanyId(value="C-laptop-seeded")

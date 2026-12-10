from __future__ import annotations

import shutil
from pathlib import Path

from erp_devops.service.copy.masker import Masker
from erp_devops.service.factories.copy_refresh_job import CopyRefreshJobFactory
from erp_devops.service.jobs.copy_refresh_job import CopyRefreshJob
from erp_devops.service.platform.utils.guard import HealthDataGuard
from erp_devops.storage.copy.company_source import CompanySourceRepository
from erp_devops.storage.copy.copy import CopyRepository
from erp_models.catalogs.copy.masking.catalog import MaskingCatalog
from erp_models.ids.company_id import CompanyId
from erp_models.ids.record_id import RecordId
from erp_models.schema.responses.copy.enums import CopyState


class TestCopyRefreshJobFactory:
    def copies_of(self, tmp_path: Path) -> CopyRepository:
        return CopyRepository(tmp_path / "copies", tmp_path / "audit.jsonl")

    def factory(self, tmp_path: Path) -> CopyRefreshJobFactory:
        source_dir = tmp_path / "source"
        source_dir.mkdir(exist_ok=True)
        fixture = Path(__file__).resolve().parents[2] / "fixtures" / "companies" / "seeded-company.json"
        shutil.copy(fixture, source_dir / "C-laptop-seeded.json")
        catalog = MaskingCatalog.model_validate(
            {"mask": "***", "default": {"personal_data_fields": ["name", "email"], "secret_fields": ["api_key"]}}
        )
        return CopyRefreshJobFactory(
            run_id=RecordId(value="R-1"),
            company_id=CompanyId(value="C-laptop-seeded"),
            copies=self.copies_of(tmp_path),
            sources=CompanySourceRepository(source_dir),
            guard=HealthDataGuard(["SC09"], False),
            masker=Masker(catalog),
        )

    def test_create_returns_a_refresh_job(self, tmp_path: Path) -> None:
        assert isinstance(self.factory(tmp_path).create(), CopyRefreshJob)

    def test_create_returns_a_new_job_at_each_call(self, tmp_path: Path) -> None:
        factory = self.factory(tmp_path)
        assert factory.create() is not factory.create()

    async def test_create_does_not_refresh_anything(self, tmp_path: Path) -> None:
        self.factory(tmp_path).create()
        assert await self.copies_of(tmp_path).read(RecordId(value="R-1")) is None

    async def test_the_job_it_builds_refreshes_the_copy_of_its_run(self, tmp_path: Path) -> None:
        job = self.factory(tmp_path).create()
        await job.execute()
        assert job.state == CopyState.READY
        saved = await self.copies_of(tmp_path).read(RecordId(value="R-1"))
        assert saved is not None
        assert saved.company_id == CompanyId(value="C-laptop-seeded")

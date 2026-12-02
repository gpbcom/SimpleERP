from __future__ import annotations

import shutil
from pathlib import Path

from erp_devops.models.copies.enums import CopyState
from erp_devops.models.masking.masking_catalog import MaskingCatalog
from erp_devops.service.copies.copy_refresh_job import CopyRefreshJob
from erp_devops.service.eligibility.health_data_guard import HealthDataGuard
from erp_devops.service.factories.copies.copy_refresh_job_factory import CopyRefreshJobFactory
from erp_devops.service.masking.masker import Masker
from erp_devops.storage.copy.copy_repository import CopyRepository


class TestCopyRefreshJobFactory:
    def copies_of(self, tmp_path: Path) -> CopyRepository:
        return CopyRepository(tmp_path / "source", tmp_path / "copies", tmp_path / "audit.jsonl")

    def factory(self, tmp_path: Path) -> CopyRefreshJobFactory:
        source_dir = tmp_path / "source"
        source_dir.mkdir(exist_ok=True)
        fixture = Path(__file__).resolve().parents[3] / "fixtures" / "companies" / "seeded_company.json"
        shutil.copy(fixture, source_dir / "C-laptop-seeded.json")
        catalog = MaskingCatalog.model_validate(
            {"mask": "***", "default": {"personal_data_fields": ["name", "email"], "secret_fields": ["api_key"]}}
        )
        return CopyRefreshJobFactory(
            run_id="R-1",
            company_id="C-laptop-seeded",
            copies=self.copies_of(tmp_path),
            guard=HealthDataGuard(["SC09"], False),
            masker=Masker(catalog),
        )

    def test_create_returns_a_refresh_job(self, tmp_path: Path) -> None:
        assert isinstance(self.factory(tmp_path).create(), CopyRefreshJob)

    def test_create_returns_a_new_job_at_each_call(self, tmp_path: Path) -> None:
        factory = self.factory(tmp_path)
        assert factory.create() is not factory.create()

    def test_create_does_not_refresh_anything(self, tmp_path: Path) -> None:
        self.factory(tmp_path).create()
        assert self.copies_of(tmp_path).saved_copy("R-1") is None

    async def test_the_job_it_builds_refreshes_the_copy_of_its_run(self, tmp_path: Path) -> None:
        job = self.factory(tmp_path).create()
        await job.execute()
        assert job.state == CopyState.READY
        saved = await self.copies_of(tmp_path).read("R-1")
        assert saved is not None
        assert saved.company_id == "C-laptop-seeded"

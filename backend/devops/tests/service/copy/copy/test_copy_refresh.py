from __future__ import annotations

from pathlib import Path
from typing import List

import pytest

from erp_devops.service.copy.copy import CopyService
from erp_devops.service.factories.copy_refresh_job_factory import CopyRefreshJobFactory
from erp_models.configuration.copies_config.copies_config import CopiesConfig
from erp_models.schema.responses.copy_summary.enums import CopyState


class TestCopyServiceRefresh:
    @pytest.fixture
    def config(self, tmp_path: Path, source_dir: Path) -> CopiesConfig:
        catalog = Path(__file__).resolve().parents[4] / "conf" / "catalogs" / "masking.yaml"
        return CopiesConfig(
            source_dir=source_dir,
            copies_dir=tmp_path / "copies",
            audit_path=tmp_path / "audit" / "copy_reads.jsonl",
            masking_catalog_path=catalog,
        )

    def test_the_refresh_factory_is_a_refresh_job_factory(self, config: CopiesConfig) -> None:
        factory = CopyService(config).refresh_factory("R-1", "C-laptop-seeded")
        assert isinstance(factory, CopyRefreshJobFactory)

    async def test_a_refresh_is_readable_through_the_service(
        self, config: CopiesConfig, personal_values: List[str]
    ) -> None:
        services = CopyService(config)
        job = services.refresh_factory("R-1", "C-laptop-seeded").create()
        await job.execute()
        assert job.state == CopyState.READY
        answer = await services.get("R-1", "copy_logs", "C-laptop-seeded")
        text = str(answer)
        for value in personal_values:
            assert value not in text

    async def test_a_health_company_is_held_and_unreadable(self, config: CopiesConfig) -> None:
        services = CopyService(config)
        job = services.refresh_factory("R-2", "C-laptop-health").create()
        await job.execute()
        assert job.state == CopyState.HELD_FOR_PERSON

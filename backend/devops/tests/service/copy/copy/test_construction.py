from __future__ import annotations

import json
from pathlib import Path
from typing import Dict

import pytest
from pydantic import JsonValue

from erp_devops.service.copy.copy import CopyService
from erp_devops.service.copy.exceptions import SECopyReadRefusedError
from erp_devops.service.factories.copy_refresh_job import CopyRefreshJobFactory
from erp_models.configuration.copy.copies import CopiesConfig
from erp_models.exceptions.errors import SEOperationNotSupportedError
from erp_models.ids.company_id import CompanyId
from erp_models.ids.record_id import RecordId
from erp_models.schema.responses.copy.enums import CopyState

COMPANY = "C-laptop-seeded"
COMPANY_ID = CompanyId(value=COMPANY)
EMAIL = "jeanne.martin@example.fr"


class TestCopyConstruction:
    @pytest.fixture
    def config(self, tmp_path: Path) -> CopiesConfig:
        source_dir = tmp_path / "source"
        source_dir.mkdir()
        company: Dict[str, JsonValue] = {
            "company_id": COMPANY,
            "country": "FR",
            "sectors": ["SC03"],
            "records": {"customers": [{"id": "CU-1", "name": "Jeanne Martin", "email": EMAIL}]},
            "logs": [f"2027-03-01T10:00:00Z ERROR invoice INV-42 failed for {EMAIL}"],
            "events": [],
            "metrics": {"http_requests_per_minute": 12.0, "error_rate": 0.02},
        }
        (source_dir / f"{COMPANY}.json").write_text(json.dumps(company), encoding="utf-8")
        return CopiesConfig(
            source_dir=source_dir,
            copies_dir=tmp_path / "copies",
            audit_path=tmp_path / "audit" / "copy_reads.jsonl",
            masking_catalog_path=Path(__file__).resolve().parents[4] / "conf" / "catalogs" / "masking.yaml",
        )

    def test_the_refresh_factory_is_a_refresh_job_factory(self, config: CopiesConfig) -> None:
        assert isinstance(CopyService(config).refresh_factory(RecordId(value="R-1"), COMPANY_ID), CopyRefreshJobFactory)

    async def test_a_refreshed_copy_is_served_masked_by_the_built_service(self, config: CopiesConfig) -> None:
        service = CopyService(config)
        job = service.refresh_factory(RecordId(value="R-1"), COMPANY_ID).create()
        await job.execute()
        assert job.state == CopyState.READY

        answer = await service.get(RecordId(value="R-1"), "copy_logs", COMPANY_ID)

        assert "INV-42" in json.dumps(answer)
        assert EMAIL not in json.dumps(answer)
        assert (await service.copy_of(RecordId(value="R-1"))).company_id == COMPANY_ID

    async def test_a_run_without_a_copy_is_refused(self, config: CopiesConfig) -> None:
        with pytest.raises(SECopyReadRefusedError):
            await CopyService(config).get(RecordId(value="R-none"), "copy_logs", COMPANY_ID)

    async def test_a_refused_read_is_audited_in_the_audit_file_of_the_configuration(self, config: CopiesConfig) -> None:
        with pytest.raises(SECopyReadRefusedError):
            await CopyService(config).get(RecordId(value="R-none"), "copy_logs", COMPANY_ID)

        assert config.audit_path.exists()

    @pytest.mark.parametrize("operation", ["create", "update", "delete", "list"])
    async def test_the_other_operations_are_not_supported(self, config: CopiesConfig, operation: str) -> None:
        service = CopyService(config)
        arguments = {
            "create": (None,),
            "update": (RecordId(value="R-1"), None),
            "delete": (RecordId(value="R-1"),),
            "list": (None,),
        }[operation]

        with pytest.raises(SEOperationNotSupportedError):
            await getattr(service, operation)(*arguments)

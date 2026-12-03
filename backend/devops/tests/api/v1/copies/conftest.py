from __future__ import annotations

import shutil
from pathlib import Path
from typing import Dict, List

import pytest
from fastapi import FastAPI
from fastapi.testclient import TestClient

from erp_devops.api.exception_handlers.run_problem_handler import RunProblemHandler
from erp_devops.api.v1.copies.copy_router import CopiesRouter
from erp_devops.models.copies_configs.copies_config import CopiesConfig
from erp_devops.service.assemblies.copy_services import CopyServices

FIXTURES = Path(__file__).resolve().parents[3] / "fixtures" / "companies"
MASKING_CATALOG = Path(__file__).resolve().parents[4] / "conf" / "catalogs" / "masking.yaml"
ERROR_CODES = MASKING_CATALOG.parent / "error_codes.yaml"
SOURCES: Dict[str, str] = {
    "C-laptop-seeded": "seeded_company.json",
    "C-laptop-health": "health_practice.json",
    "C-laptop-unknown": "unknown_sectors.json",
}
PERSONAL_VALUES: List[str] = [
    "Jeanne Martin",
    "jeanne.martin@example.fr",
    "+33 6 12 34 56 78",
    "FR7630006000011234567890189",
    "Paul Durand",
    "paul.durand@example.fr",
    "sk-test-0123456789abcdef",
    "eyJhbGciOi.test.token",
    "Luc Bernard",
    "luc.bernard@example.fr",
    "Anne Petit",
]


@pytest.fixture
def personal_values() -> List[str]:
    return list(PERSONAL_VALUES)


@pytest.fixture
def copies_config(tmp_path: Path) -> CopiesConfig:
    source_dir = tmp_path / "sources"
    source_dir.mkdir()
    for company_id, file_name in SOURCES.items():
        shutil.copy(FIXTURES / file_name, source_dir / f"{company_id}.json")
    return CopiesConfig(
        source_dir=source_dir,
        copies_dir=tmp_path / "copies",
        audit_path=tmp_path / "audit" / "copy_reads.jsonl",
        masking_catalog_path=MASKING_CATALOG,
    )


@pytest.fixture
def services(copies_config: CopiesConfig) -> CopyServices:
    return CopyServices(copies_config)


@pytest.fixture
def client(services: CopyServices) -> TestClient:
    app = FastAPI()
    RunProblemHandler(ERROR_CODES).register(app)
    app.include_router(CopiesRouter(services).router)
    return TestClient(app)

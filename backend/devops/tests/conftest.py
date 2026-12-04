from __future__ import annotations

import shutil
from pathlib import Path
from typing import List

import pytest

from erp_devops.service.health_data_guard.health_data_guard import HealthDataGuard
from erp_devops.service.masker.masker import Masker
from erp_devops.storage.company_source.company_source import CompanySourceRepository
from erp_devops.storage.copy.copy import CopyRepository
from erp_models.catalogs.masking.masking_catalog import MaskingCatalog


@pytest.fixture(autouse=True)
def service_folder(monkeypatch: pytest.MonkeyPatch) -> Path:
    """Run each test from the service folder, where ``conf/`` is, whatever the folder pytest started in."""
    folder = Path(__file__).resolve().parents[1]
    monkeypatch.chdir(folder)
    return folder


@pytest.fixture
def source_dir(tmp_path: Path) -> Path:
    """Return a folder holding copies of the three seeded-company fixtures, named by company id."""
    folder = tmp_path / "source"
    folder.mkdir()
    fixtures = Path(__file__).resolve().parent / "fixtures" / "companies"
    shutil.copy(fixtures / "seeded_company.json", folder / "C-laptop-seeded.json")
    shutil.copy(fixtures / "health_practice.json", folder / "C-laptop-health.json")
    shutil.copy(fixtures / "unknown_sectors.json", folder / "C-laptop-unknown.json")
    return folder


@pytest.fixture
def copies_dir(tmp_path: Path) -> Path:
    """Return the folder of the saved copies."""
    return tmp_path / "copies"


@pytest.fixture
def audit_path(tmp_path: Path) -> Path:
    """Return the path of the read audit file."""
    return tmp_path / "audit" / "copy_reads.jsonl"


@pytest.fixture
def copies(copies_dir: Path, audit_path: Path) -> CopyRepository:
    return CopyRepository(copies_dir, audit_path)


@pytest.fixture
def sources(source_dir: Path) -> CompanySourceRepository:
    return CompanySourceRepository(source_dir)


@pytest.fixture
def masker() -> Masker:
    catalog = MaskingCatalog.model_validate(
        {
            "mask": "***",
            "default": {
                "personal_data_fields": ["name", "email", "phone", "iban"],
                "secret_fields": ["api_key", "password", "token"],
                "text_patterns": [
                    r"[\w.+-]+@[\w-]+\.[\w.]+",
                    r"\+\d{2}( \d{2}){5}",
                    r"\b[A-Z]{2}\d{2}[A-Z0-9]{11,30}\b",
                    r"Bearer\s+\S+",
                ],
            },
        }
    )
    return Masker(catalog)


@pytest.fixture
def guard() -> HealthDataGuard:
    return HealthDataGuard(["SC09"], False)


@pytest.fixture
def personal_values() -> List[str]:
    """Return the personal and secret values of the fixtures that no answer may carry."""
    return [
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

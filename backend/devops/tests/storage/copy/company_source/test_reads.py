from __future__ import annotations

import json
from pathlib import Path

import pytest

from erp_devops.storage.copy.company_source import CompanySourceRepository
from erp_devops.storage.copy.exceptions import (
    SECompanySourceNotFoundError,
    SECompanySourceStorageError,
    SECompanySourceUnreadableError,
)
from erp_models.ids.company_id import CompanyId
from erp_models.records.copy.company.source import CompanySource
from tests.storage.copy.company_source.helpers import a_repository


class TestReads:
    def test_the_errors_are_company_source_storage_errors(self) -> None:
        assert issubclass(SECompanySourceNotFoundError, SECompanySourceStorageError)
        assert issubclass(SECompanySourceUnreadableError, SECompanySourceStorageError)

    async def test_the_source_of_the_seeded_company_has_all_its_data(self, tmp_path: Path) -> None:
        content = await a_repository(tmp_path, "seeded-company").read(CompanyId(value="C-laptop-seeded"))

        assert content is not None
        assert content.root["company_id"] == "C-laptop-seeded"
        assert content.root["country"] == "FR"
        assert content.root["sectors"] == ["SC03"]
        assert "records" in content.root
        assert len(content.root["logs"]) == 2

    async def test_the_source_of_a_company_with_unknown_sectors_has_no_sectors(self, tmp_path: Path) -> None:
        content = await a_repository(tmp_path, "unknown-sectors").read(CompanyId(value="C-laptop-unknown"))

        assert content is not None
        assert content.root.get("sectors") is None

    async def test_the_source_of_a_health_practice_lists_its_sector(self, tmp_path: Path) -> None:
        content = await a_repository(tmp_path, "health-practice").read(CompanyId(value="C-laptop-health"))

        assert content is not None
        assert content.root["sectors"] == ["SC09"]

    async def test_the_source_is_read_as_it_is_even_when_its_data_is_broken(self, tmp_path: Path) -> None:
        source = tmp_path / "source"
        source.mkdir()
        content = {"company_id": "C-1", "country": "FR", "sectors": ["SC03"], "metrics": {"x": "not a number"}}
        (source / "C-1.json").write_text(json.dumps(content), encoding="utf-8")

        assert await CompanySourceRepository(source).read(CompanyId(value="C-1")) == CompanySource(root=content)

    @pytest.mark.parametrize("company_id", ["C-nobody", "../C-1", "a/b"])
    async def test_a_company_without_a_file_is_not_found(self, tmp_path: Path, company_id: str) -> None:
        with pytest.raises(SECompanySourceNotFoundError):
            await a_repository(tmp_path).read(CompanyId(value=company_id))

    @pytest.mark.parametrize("content", ["{not json", "[1, 2]", ""])
    async def test_a_file_that_is_not_a_json_object_is_unreadable(self, tmp_path: Path, content: str) -> None:
        source = tmp_path / "source"
        source.mkdir()
        (source / "C-1.json").write_text(content, encoding="utf-8")

        with pytest.raises(SECompanySourceUnreadableError):
            await CompanySourceRepository(source).read(CompanyId(value="C-1"))

    async def test_reading_never_writes_in_the_source_folder(self, tmp_path: Path) -> None:
        repository = a_repository(tmp_path, "seeded-company")
        before = sorted(path.name for path in (tmp_path / "source").iterdir())

        await repository.read(CompanyId(value="C-laptop-seeded"))

        assert sorted(path.name for path in (tmp_path / "source").iterdir()) == before

from __future__ import annotations

import json
from pathlib import Path

import pytest

from erp_devops.storage.copy.copy_repository import CopyRepository
from erp_devops.storage.copy.exceptions import (
    SECompanySourceNotFoundError,
    SECopyStorageError,
    SECopyStorageUnreadableError,
)
from tests.storage.copy.copy_repository.helpers import a_repository


class TestLiveSource:
    def test_the_errors_are_copy_storage_errors(self) -> None:
        assert issubclass(SECompanySourceNotFoundError, SECopyStorageError)
        assert issubclass(SECopyStorageUnreadableError, SECopyStorageError)

    def test_the_profile_of_the_seeded_company_has_its_country_and_sectors(self, tmp_path: Path) -> None:
        profile = a_repository(tmp_path, "seeded_company").profile("C-laptop-seeded")

        assert profile.company_id == "C-laptop-seeded"
        assert profile.country == "FR"
        assert profile.sectors == ["SC03"]

    def test_the_profile_of_a_company_with_unknown_sectors_has_none(self, tmp_path: Path) -> None:
        assert a_repository(tmp_path, "unknown_sectors").profile("C-laptop-unknown").sectors is None

    def test_the_profile_of_a_health_practice_lists_its_sector(self, tmp_path: Path) -> None:
        assert a_repository(tmp_path, "health_practice").profile("C-laptop-health").sectors == ["SC09"]

    def test_the_snapshot_of_the_seeded_company_has_all_its_data(self, tmp_path: Path) -> None:
        snapshot = a_repository(tmp_path, "seeded_company").snapshot("C-laptop-seeded")

        assert snapshot.records["customers"][0]["iban"] == "FR7630006000011234567890189"
        assert snapshot.records["users"][0]["api_key"] == "sk-test-0123456789abcdef"
        assert len(snapshot.logs) == 2
        assert snapshot.events[0]["kind"] == "invoice.failed"
        assert snapshot.metrics == {"http_requests_per_minute": 12.0, "error_rate": 0.02}

    def test_the_profile_reads_only_the_identity_of_a_file_whose_data_is_broken(self, tmp_path: Path) -> None:
        source = tmp_path / "source"
        source.mkdir()
        content = {"company_id": "C-1", "country": "FR", "sectors": ["SC03"], "metrics": {"x": "not a number"}}
        (source / "C-1.json").write_text(json.dumps(content), encoding="utf-8")
        repository = CopyRepository(source, tmp_path / "copies", tmp_path / "audit.jsonl")

        assert repository.profile("C-1").company_id == "C-1"
        with pytest.raises(SECopyStorageUnreadableError):
            repository.snapshot("C-1")

    def test_a_profile_without_a_file_is_not_found(self, tmp_path: Path) -> None:
        with pytest.raises(SECompanySourceNotFoundError):
            a_repository(tmp_path).profile("C-nobody")

    def test_a_snapshot_without_a_file_is_not_found(self, tmp_path: Path) -> None:
        with pytest.raises(SECompanySourceNotFoundError):
            a_repository(tmp_path).snapshot("C-nobody")

    @pytest.mark.parametrize("content", ["{not json", "[1, 2]", '{"company_id": "C-1", "country": "France"}', ""])
    def test_a_file_that_is_not_a_valid_company_is_unreadable(self, tmp_path: Path, content: str) -> None:
        source = tmp_path / "source"
        source.mkdir()
        (source / "C-1.json").write_text(content, encoding="utf-8")
        repository = CopyRepository(source, tmp_path / "copies", tmp_path / "audit.jsonl")

        with pytest.raises(SECopyStorageUnreadableError):
            repository.profile("C-1")
        with pytest.raises(SECopyStorageUnreadableError):
            repository.snapshot("C-1")

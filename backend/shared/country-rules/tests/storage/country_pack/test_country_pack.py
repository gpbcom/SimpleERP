from __future__ import annotations

import logging
from pathlib import Path
from typing import ClassVar, Optional

import pytest

from erp_country_rules.storage.country_pack.country_pack import CountryPackRepository
from erp_models.base.no_payload import NoPayload
from erp_models.catalogs.country.exceptions import SECountryPackUnreadable
from erp_models.configuration.country_rules import CountryRulesConfig
from erp_models.exceptions.errors import SECountryPackNotFoundError, SEOperationNotSupportedError


class TestCountryPackRepository:
    PACK_TEXT: ClassVar[str] = (
        'country: ZZ\nversion: "2026.11"\n'
        "rules:\n"
        "  - rule: standard-rate\n"
        "    versions:\n"
        '      - {valid_from: "2024-01-01", valid_to: "2025-12-31", value: "19.6"}\n'
        '      - {valid_from: "2026-01-01", value: "20"}\n'
    )

    def write_pack(self, packs_dir: Path, text: str = PACK_TEXT) -> Path:
        path = packs_dir / "zz" / "rules.yaml"
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")
        return path

    def repository(self, packs_dir: Path, logger: Optional[logging.Logger] = None) -> CountryPackRepository:
        return CountryPackRepository(CountryRulesConfig(packs_dir=packs_dir), logger)

    @pytest.mark.parametrize("country", ["ZZ", "zz", " ZZ ", "Zz"])
    async def test_a_country_is_found_whatever_its_case_and_spaces(self, tmp_path: Path, country: str) -> None:
        self.write_pack(tmp_path)
        pack = await self.repository(tmp_path).read(country)
        assert pack.country == "ZZ"
        assert pack.version == "2026.11"
        assert len(pack.rules) == 1
        assert len(pack.rules[0].versions) == 2

    async def test_the_second_read_returns_the_same_object(self, tmp_path: Path) -> None:
        self.write_pack(tmp_path)
        repository = self.repository(tmp_path)
        assert await repository.read("ZZ") is await repository.read("zz")

    async def test_the_second_read_does_not_read_the_file_again(self, tmp_path: Path) -> None:
        path = self.write_pack(tmp_path)
        repository = self.repository(tmp_path)
        first = await repository.read("ZZ")
        path.unlink()
        assert await repository.read(" zz ") is first

    async def test_a_country_without_a_pack_file_is_not_found(self, tmp_path: Path) -> None:
        with pytest.raises(SECountryPackNotFoundError):
            await self.repository(tmp_path).read("QQ")

    @pytest.mark.parametrize("country", ["ZZZ", "../zz", "", "z1", " ", "Z", "é", "z/", "..", "zz/../zz"])
    async def test_a_country_that_is_not_two_ascii_letters_is_not_found(self, tmp_path: Path, country: str) -> None:
        self.write_pack(tmp_path)
        with pytest.raises(SECountryPackNotFoundError):
            await self.repository(tmp_path).read(country)

    async def test_a_malformed_yaml_file_is_unreadable(self, tmp_path: Path) -> None:
        self.write_pack(tmp_path, "country: [ZZ\nversion: : :\n")
        with pytest.raises(SECountryPackUnreadable):
            await self.repository(tmp_path).read("ZZ")

    async def test_a_failed_read_is_not_kept(self, tmp_path: Path) -> None:
        path = self.write_pack(tmp_path, "country: [ZZ\n")
        repository = self.repository(tmp_path)
        with pytest.raises(SECountryPackUnreadable):
            await repository.read("ZZ")
        path.write_text(self.PACK_TEXT, encoding="utf-8")
        assert (await repository.read("ZZ")).version == "2026.11"

    async def test_the_given_logger_receives_the_log(self, tmp_path: Path, caplog: pytest.LogCaptureFixture) -> None:
        self.write_pack(tmp_path)
        logger = logging.getLogger("test.country_pack_repository")
        with caplog.at_level(logging.DEBUG, logger=logger.name):
            await self.repository(tmp_path, logger).read("ZZ")
        assert any(record.name == logger.name for record in caplog.records)

    async def test_a_missing_pack_is_logged_as_an_error_before_it_is_raised(
        self, tmp_path: Path, caplog: pytest.LogCaptureFixture
    ) -> None:
        logger = logging.getLogger("test.country_pack_repository")
        with caplog.at_level(logging.DEBUG, logger=logger.name), pytest.raises(SECountryPackNotFoundError):
            await self.repository(tmp_path, logger).read("QQ")
        assert any(record.name == logger.name and record.levelno == logging.ERROR for record in caplog.records)

    async def test_the_first_record_of_read_is_an_info_start_line(
        self, tmp_path: Path, caplog: pytest.LogCaptureFixture
    ) -> None:
        self.write_pack(tmp_path)
        logger = logging.getLogger("test.country_pack_repository")
        with caplog.at_level(logging.DEBUG, logger=logger.name):
            await self.repository(tmp_path, logger).read("ZZ")
        records = [record for record in caplog.records if record.name == logger.name]
        assert records[0].levelno == logging.INFO
        assert records[0].getMessage().startswith("Start ")

    async def test_a_refused_country_appears_in_no_log_message(
        self, tmp_path: Path, caplog: pytest.LogCaptureFixture
    ) -> None:
        logger = logging.getLogger("test.country_pack_repository_refused")
        with caplog.at_level(logging.DEBUG, logger=logger.name), pytest.raises(SECountryPackNotFoundError):
            await self.repository(tmp_path, logger).read("forged\nline")
        assert not any("forged" in record.getMessage() for record in caplog.records)

    async def test_reading_without_a_key_is_not_found(self, tmp_path: Path) -> None:
        """Check that reading with no key raises the not-found error.

        Args:
            tmp_path (Path): The packs folder.

        Raises:
            SECountryPackNotFoundError: Expected from the read.
        """
        with pytest.raises(SECountryPackNotFoundError):
            await self.repository(tmp_path).read()

    @pytest.mark.parametrize("operation", ["create", "update", "delete", "list"])
    async def test_an_unsupported_operation_is_refused(self, tmp_path: Path, operation: str) -> None:
        """Check that create, update, delete and list are refused.

        Args:
            tmp_path (Path): The packs folder.
            operation (str): The operation name.

        Raises:
            SEOperationNotSupportedError: Expected from the operation.
        """
        repository = self.repository(tmp_path)
        calls = {
            "create": lambda: repository.create(NoPayload()),
            "update": lambda: repository.update("ZZ", NoPayload()),
            "delete": lambda: repository.delete("ZZ"),
            "list": lambda: repository.list(),
        }
        with pytest.raises(SEOperationNotSupportedError):
            await calls[operation]()

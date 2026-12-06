from __future__ import annotations

# Standard library imports
from typing import Dict, Type

# Third-party imports
import pytest
from pydantic import JsonValue, ValidationError

# First-party imports
from erp_models.configuration.copy.copies_config.copies_config import CopiesConfig
from erp_models.configuration.copy.copies_config.exceptions.copies_config_exceptions import (
    SECopiesConfigInvalidAuditPath,
    SECopiesConfigInvalidCopiesDir,
    SECopiesConfigInvalidHdsCertifiedPath,
    SECopiesConfigInvalidHealthDataSectors,
    SECopiesConfigInvalidMaskingCatalogPath,
    SECopiesConfigInvalidSourceDir,
    SEInvalidCopiesConfigException,
)


class TestCopiesConfig:
    def test_defaults(self) -> None:
        config = CopiesConfig()
        assert str(config.source_dir) == "data/sources"
        assert str(config.copies_dir) == "data/copies"
        assert str(config.audit_path) == "data/audit/copy_reads.jsonl"
        assert str(config.masking_catalog_path) == "conf/catalogs/masking.yaml"
        assert config.health_data_sectors == ["SC09"]
        assert config.hds_certified_path is False

    def test_full_valid_construction(self) -> None:
        config = CopiesConfig(
            source_dir="var/sources",
            copies_dir="var/copies",
            audit_path="var/reads.jsonl",
            masking_catalog_path="other/masking.yaml",
            health_data_sectors=["SC09", "SC12"],
            hds_certified_path=True,
        )
        assert str(config.source_dir) == "var/sources"
        assert str(config.copies_dir) == "var/copies"
        assert str(config.audit_path) == "var/reads.jsonl"
        assert str(config.masking_catalog_path) == "other/masking.yaml"
        assert config.health_data_sectors == ["SC09", "SC12"]
        assert config.hds_certified_path is True

    @pytest.mark.parametrize(
        "name",
        [
            "source_dir",
            "copies_dir",
            "audit_path",
            "masking_catalog_path",
            "health_data_sectors",
            "hds_certified_path",
        ],
    )
    def test_none_becomes_the_default(self, name: str) -> None:
        values: Dict[str, JsonValue] = {name: None}
        assert getattr(CopiesConfig(**values), name) == getattr(CopiesConfig(), name)

    @pytest.mark.parametrize(
        ("name", "value", "error"),
        [
            ("source_dir", "", SECopiesConfigInvalidSourceDir),
            ("source_dir", 12, SECopiesConfigInvalidSourceDir),
            ("copies_dir", "  ", SECopiesConfigInvalidCopiesDir),
            ("copies_dir", 12, SECopiesConfigInvalidCopiesDir),
            ("audit_path", "", SECopiesConfigInvalidAuditPath),
            ("audit_path", 3, SECopiesConfigInvalidAuditPath),
            ("masking_catalog_path", "", SECopiesConfigInvalidMaskingCatalogPath),
            ("masking_catalog_path", 3, SECopiesConfigInvalidMaskingCatalogPath),
            ("health_data_sectors", [], SECopiesConfigInvalidHealthDataSectors),
            ("health_data_sectors", "SC09", SECopiesConfigInvalidHealthDataSectors),
            ("health_data_sectors", ["SC9"], SECopiesConfigInvalidHealthDataSectors),
            ("health_data_sectors", ["sc09"], SECopiesConfigInvalidHealthDataSectors),
            ("health_data_sectors", ["SC091"], SECopiesConfigInvalidHealthDataSectors),
            ("health_data_sectors", ["SC09", 9], SECopiesConfigInvalidHealthDataSectors),
            ("hds_certified_path", "yes", SECopiesConfigInvalidHdsCertifiedPath),
            ("hds_certified_path", 1, SECopiesConfigInvalidHdsCertifiedPath),
        ],
    )
    def test_rejects_bad_values(self, name: str, value: JsonValue, error: Type[Exception]) -> None:
        values: Dict[str, JsonValue] = {name: value}
        with pytest.raises(error) as raised:
            CopiesConfig(**values)
        assert isinstance(raised.value, SEInvalidCopiesConfigException)

    def test_rejects_unknown_keys(self) -> None:
        with pytest.raises(ValidationError):
            CopiesConfig.model_validate({"unknown": 1})

    def test_round_trip(self) -> None:
        config = CopiesConfig(copies_dir="var/copies", hds_certified_path=True)
        assert CopiesConfig.model_validate(config.model_dump()) == config
        assert CopiesConfig.model_validate_json(config.model_dump_json()) == config

    def test_the_model_is_strict_and_validates_its_defaults(self) -> None:
        assert CopiesConfig.model_config["extra"] == "forbid"
        assert CopiesConfig.model_config["validate_default"] is True

from __future__ import annotations

# Standard library imports
from typing import Dict, Type

# Third-party imports
import pytest
from pydantic import JsonValue, ValidationError

# First-party imports
from erp_models.configuration.copy.copies import CopiesConfig
from erp_models.configuration.copy.exceptions.copies_config_exceptions import (
    SECopiesConfigInvalidHdsCertifiedPath,
    SECopiesConfigInvalidHealthDataSectors,
    SECopiesConfigInvalidMaskingCatalogPath,
    SEInvalidCopiesConfigException,
)


class TestCopiesConfig:
    """The tests of ``CopiesConfig``."""

    def test_defaults(self) -> None:
        """Check that the defaults are the masking catalog, the sector ``SC09`` and a path that is not HDS certified."""
        config = CopiesConfig()
        assert str(config.masking_catalog_path) == "conf/catalogs/masking.yaml"
        assert config.health_data_sectors == ["SC09"]
        assert config.hds_certified_path is False

    def test_full_valid_construction(self) -> None:
        """Check that every field is kept when all of them are given valid values."""
        config = CopiesConfig(
            masking_catalog_path="other/masking.yaml",
            health_data_sectors=["SC09", "SC12"],
            hds_certified_path=True,
        )
        assert str(config.masking_catalog_path) == "other/masking.yaml"
        assert config.health_data_sectors == ["SC09", "SC12"]
        assert config.hds_certified_path is True

    @pytest.mark.parametrize(
        "name",
        [
            "masking_catalog_path",
            "health_data_sectors",
            "hds_certified_path",
        ],
    )
    def test_none_becomes_the_default(self, name: str) -> None:
        """Check that giving ``None`` for a field gives its default.

        Args:
            name (str): The name of the field.
        """
        values: Dict[str, JsonValue] = {name: None}
        assert getattr(CopiesConfig(**values), name) == getattr(CopiesConfig(), name)

    @pytest.mark.parametrize(
        ("name", "value", "error"),
        [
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
        """Check that a bad value raises the exception of its field, which belongs to the family of the model.

        Args:
            name (str): The name of the field.
            value (JsonValue): The bad value.
            error (Type[Exception]): The exception expected.
        """
        values: Dict[str, JsonValue] = {name: value}
        with pytest.raises(error) as raised:
            CopiesConfig(**values)
        assert isinstance(raised.value, SEInvalidCopiesConfigException)

    @pytest.mark.parametrize("key", ["unknown", "source_dir", "copies_dir", "audit_path"])
    def test_rejects_unknown_keys_and_the_removed_paths(self, key: str) -> None:
        """Check that an unknown key and the removed path keys are refused.

        Args:
            key (str): The key to give.
        """
        with pytest.raises(ValidationError):
            CopiesConfig.model_validate({key: "data/x"})

    def test_round_trip(self) -> None:
        """Check that the configuration is rebuilt equal from its dictionary and from its JSON."""
        config = CopiesConfig(masking_catalog_path="var/m.yaml", hds_certified_path=True)
        assert CopiesConfig.model_validate(config.model_dump()) == config
        assert CopiesConfig.model_validate_json(config.model_dump_json()) == config

    def test_the_model_is_strict_and_validates_its_defaults(self) -> None:
        """Check that the model forbids extra keys and validates its defaults."""
        assert CopiesConfig.model_config["extra"] == "forbid"
        assert CopiesConfig.model_config["validate_default"] is True

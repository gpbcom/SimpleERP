from __future__ import annotations

# Standard library imports
from typing import Dict, Type

# Third-party imports
import pytest
from pydantic import JsonValue, ValidationError

# First-party imports
from erp_models.configuration.request.intake_config.exceptions.intake_config_exceptions import (
    SEIntakeConfigInvalidHdsCertifiedModelPath,
    SEIntakeConfigInvalidHealthSectors,
    SEIntakeConfigInvalidRecordsDir,
    SEIntakeConfigInvalidRetryBaseWaitMs,
    SEIntakeConfigInvalidSanitiserCatalogPath,
    SEIntakeConfigInvalidSecretsDir,
    SEIntakeConfigInvalidSecurityTermsPath,
    SEInvalidIntakeConfigException,
)
from erp_models.configuration.request.intake_config.intake_config import IntakeConfig


class TestIntakeConfig:
    def test_defaults(self) -> None:
        config = IntakeConfig()
        assert str(config.records_dir) == "data/intake"
        assert str(config.secrets_dir) == "/run/secrets"
        assert config.retry_base_wait_ms == 1000
        assert config.health_sectors == ["SC09"]
        assert config.hds_certified_model_path is False
        assert str(config.sanitiser_catalog_path) == "conf/catalogs/sanitiser-patterns.yaml"
        assert str(config.security_terms_path) == "conf/catalogs/security-terms.yaml"

    def test_the_bounds_of_the_retry_wait_are_written_as_class_variables(self) -> None:
        assert IntakeConfig.RETRY_BASE_WAIT_MS_MIN == 1
        assert IntakeConfig.RETRY_BASE_WAIT_MS_MAX == 60000

    def test_full_valid_construction(self) -> None:
        config = IntakeConfig(
            records_dir="var/intake",
            secrets_dir="/secrets",
            retry_base_wait_ms=250,
            health_sectors=["SC09", "SC12"],
            hds_certified_model_path=True,
            sanitiser_catalog_path="other/patterns.yaml",
            security_terms_path="other/terms.yaml",
        )
        assert str(config.records_dir) == "var/intake"
        assert str(config.secrets_dir) == "/secrets"
        assert config.retry_base_wait_ms == 250
        assert config.health_sectors == ["SC09", "SC12"]
        assert config.hds_certified_model_path is True
        assert str(config.sanitiser_catalog_path) == "other/patterns.yaml"
        assert str(config.security_terms_path) == "other/terms.yaml"

    @pytest.mark.parametrize(
        "name",
        [
            "records_dir",
            "secrets_dir",
            "retry_base_wait_ms",
            "health_sectors",
            "hds_certified_model_path",
            "sanitiser_catalog_path",
            "security_terms_path",
        ],
    )
    def test_none_becomes_the_default(self, name: str) -> None:
        values: Dict[str, JsonValue] = {name: None}
        assert getattr(IntakeConfig(**values), name) == getattr(IntakeConfig(), name)

    @pytest.mark.parametrize(
        ("name", "value", "error"),
        [
            ("records_dir", "", SEIntakeConfigInvalidRecordsDir),
            ("records_dir", "   ", SEIntakeConfigInvalidRecordsDir),
            ("records_dir", 12, SEIntakeConfigInvalidRecordsDir),
            ("secrets_dir", "", SEIntakeConfigInvalidSecretsDir),
            ("secrets_dir", 12, SEIntakeConfigInvalidSecretsDir),
            ("retry_base_wait_ms", 0, SEIntakeConfigInvalidRetryBaseWaitMs),
            ("retry_base_wait_ms", 60001, SEIntakeConfigInvalidRetryBaseWaitMs),
            ("retry_base_wait_ms", True, SEIntakeConfigInvalidRetryBaseWaitMs),
            ("retry_base_wait_ms", "1000", SEIntakeConfigInvalidRetryBaseWaitMs),
            ("retry_base_wait_ms", 1.5, SEIntakeConfigInvalidRetryBaseWaitMs),
            ("health_sectors", "SC09", SEIntakeConfigInvalidHealthSectors),
            ("health_sectors", ["SC9"], SEIntakeConfigInvalidHealthSectors),
            ("health_sectors", ["sc09"], SEIntakeConfigInvalidHealthSectors),
            ("health_sectors", ["SC091"], SEIntakeConfigInvalidHealthSectors),
            ("health_sectors", ["SC09", 9], SEIntakeConfigInvalidHealthSectors),
            ("hds_certified_model_path", "yes", SEIntakeConfigInvalidHdsCertifiedModelPath),
            ("hds_certified_model_path", 1, SEIntakeConfigInvalidHdsCertifiedModelPath),
            ("sanitiser_catalog_path", "", SEIntakeConfigInvalidSanitiserCatalogPath),
            ("sanitiser_catalog_path", 3, SEIntakeConfigInvalidSanitiserCatalogPath),
            ("security_terms_path", "", SEIntakeConfigInvalidSecurityTermsPath),
            ("security_terms_path", 3, SEIntakeConfigInvalidSecurityTermsPath),
        ],
    )
    def test_rejects_bad_values(self, name: str, value: JsonValue, error: Type[Exception]) -> None:
        values: Dict[str, JsonValue] = {name: value}
        with pytest.raises(error) as raised:
            IntakeConfig(**values)
        assert isinstance(raised.value, SEInvalidIntakeConfigException)

    @pytest.mark.parametrize("value", [1, 1000, 60000])
    def test_the_retry_wait_accepts_its_bounds(self, value: int) -> None:
        assert IntakeConfig(retry_base_wait_ms=value).retry_base_wait_ms == value

    def test_rejects_unknown_keys(self) -> None:
        with pytest.raises(ValidationError):
            IntakeConfig.model_validate({"unknown": 1})

    def test_round_trip(self) -> None:
        config = IntakeConfig(retry_base_wait_ms=500, hds_certified_model_path=True)
        assert IntakeConfig.model_validate(config.model_dump()) == config
        assert IntakeConfig.model_validate_json(config.model_dump_json()) == config

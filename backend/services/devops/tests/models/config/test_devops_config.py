from __future__ import annotations

import pytest
from pydantic import ValidationError

from erp_devops.models.config.devops_config import DevopsConfig
from erp_devops.models.config.intake.github_app_config import GithubAppConfig
from erp_devops.models.config.intake.intake_config import IntakeConfig


class TestDevopsConfig:
    def test_defaults(self) -> None:
        config = DevopsConfig()
        assert config.intake == IntakeConfig()
        assert config.github == GithubAppConfig()

    def test_the_sections_are_the_intake_and_the_github_app(self) -> None:
        assert set(DevopsConfig.model_fields) == {"intake", "github", "triage_targets"}

    @pytest.mark.parametrize("name", ["host", "port"])
    def test_the_address_and_the_port_are_uvicorns_not_the_services(self, name: str) -> None:
        assert name not in DevopsConfig.model_fields

    def test_an_empty_mapping_builds_the_defaults(self) -> None:
        assert DevopsConfig.model_validate({}) == DevopsConfig()

    def test_the_model_is_strict_and_frozen(self) -> None:
        assert DevopsConfig.model_config["extra"] == "forbid"
        assert DevopsConfig.model_config["validate_default"] is True
        assert DevopsConfig.model_config["frozen"] is True

    @pytest.mark.parametrize("key", ["host", "port", "unknown"])
    def test_rejects_unknown_keys(self, key: str) -> None:
        with pytest.raises(ValidationError):
            DevopsConfig.model_validate({key: 1})

    def test_round_trip(self) -> None:
        config = DevopsConfig()
        assert DevopsConfig.model_validate(config.model_dump()) == config
        assert DevopsConfig.model_validate_json(config.model_dump_json()) == config

    def test_assigning_an_attribute_is_refused(self) -> None:
        config = DevopsConfig()
        with pytest.raises(ValidationError):
            config.port = 8000  # type: ignore[attr-defined]

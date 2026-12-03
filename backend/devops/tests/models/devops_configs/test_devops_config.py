from __future__ import annotations

from typing import Dict

import pytest
from pydantic import JsonValue, ValidationError

from erp_devops.models.copies_configs.copies_config import CopiesConfig
from erp_devops.models.devops_configs.devops_config import DevopsConfig
from erp_devops.models.devops_configs.exceptions.devops_config_exceptions import (
    SEDevopsConfigInvalidStore,
    SEInvalidDevopsConfigException,
)
from erp_devops.models.github_app_configs.github_app_config import GithubAppConfig
from erp_devops.models.intake_configs.intake_config import IntakeConfig
from erp_devops.models.store.store_config import StoreConfig


class TestDevopsConfig:
    def test_defaults(self) -> None:
        config = DevopsConfig()
        assert config.intake == IntakeConfig()
        assert config.github == GithubAppConfig()
        assert config.copies == CopiesConfig()

    def test_the_sections_are_the_intake_and_the_github_app(self) -> None:
        assert set(DevopsConfig.model_fields) == {
            "intake",
            "github",
            "triage_targets",
            "store",
            "copies",
            "budgets",
            "quality",
        }

    def test_the_copies_section_round_trips(self) -> None:
        config = DevopsConfig(copies={"copies_dir": "var/copies"})
        assert config.copies == CopiesConfig(copies_dir="var/copies")
        assert DevopsConfig.model_validate(config.model_dump()) == config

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

    def test_the_store_defaults_to_the_default_store_config(self) -> None:
        assert DevopsConfig().store == StoreConfig()

    def test_the_store_is_a_field_of_the_model(self) -> None:
        assert "store" in DevopsConfig.model_fields

    def test_a_store_mapping_is_accepted(self) -> None:
        config = DevopsConfig(store={"runs_path": "var/runs.jsonl"})
        assert config.store.runs_path == "var/runs.jsonl"
        assert config.store.audit_path == StoreConfig().audit_path

    def test_a_store_config_is_accepted(self) -> None:
        store = StoreConfig(audit_path="var/audit.jsonl")
        assert DevopsConfig(store=store).store == store

    def test_a_none_store_becomes_the_default(self) -> None:
        values: Dict[str, JsonValue] = {"store": None}
        assert DevopsConfig(**values).store == StoreConfig()

    @pytest.mark.parametrize("value", ["data", ["data"], 12])
    def test_a_store_that_is_not_a_mapping_is_refused(self, value: JsonValue) -> None:
        values: Dict[str, JsonValue] = {"store": value}
        with pytest.raises(SEDevopsConfigInvalidStore) as raised:
            DevopsConfig(**values)
        assert isinstance(raised.value, SEInvalidDevopsConfigException)

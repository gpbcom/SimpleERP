from __future__ import annotations

from typing import Dict

import pytest
from pydantic import JsonValue, ValidationError

from erp_models.configuration.copy.copies_config.copies_config import CopiesConfig
from erp_models.configuration.github.app_config.app_config import GithubAppConfig
from erp_models.configuration.github.vulnerability_case_config.vulnerability_case_config import (
    VulnerabilityCaseConfig,
)
from erp_models.configuration.platform.devops_config.devops_config import DevOpsConfig
from erp_models.configuration.platform.devops_config.exceptions.devops_config_exceptions import (
    SEDevOpsConfigInvalidRequestStatus,
    SEDevOpsConfigInvalidStore,
    SEDevOpsConfigInvalidVulnerabilityCases,
    SEInvalidDevOpsConfigException,
)
from erp_models.configuration.platform.store_config.store_config import StoreConfig
from erp_models.configuration.request.intake_config.intake_config import IntakeConfig
from erp_models.configuration.request.status_config.status_config import RequestStatusConfig


class TestDevOpsConfig:
    def test_defaults(self) -> None:
        config = DevOpsConfig()
        assert config.intake == IntakeConfig()
        assert config.github == GithubAppConfig()
        assert config.copies == CopiesConfig()

    def test_the_sections_are_the_intake_and_the_github_app(self) -> None:
        assert set(DevOpsConfig.model_fields) == {
            "intake",
            "github",
            "triage_targets",
            "store",
            "copies",
            "budgets",
            "quality",
            "request_status",
            "vulnerability_cases",
        }

    def test_the_copies_section_round_trips(self) -> None:
        config = DevOpsConfig(copies={"copies_dir": "var/copies"})
        assert config.copies == CopiesConfig(copies_dir="var/copies")
        assert DevOpsConfig.model_validate(config.model_dump()) == config

    @pytest.mark.parametrize("name", ["host", "port"])
    def test_the_address_and_the_port_are_uvicorns_not_the_services(self, name: str) -> None:
        assert name not in DevOpsConfig.model_fields

    def test_an_empty_mapping_builds_the_defaults(self) -> None:
        assert DevOpsConfig.model_validate({}) == DevOpsConfig()

    def test_the_model_is_strict_and_frozen(self) -> None:
        assert DevOpsConfig.model_config["extra"] == "forbid"
        assert DevOpsConfig.model_config["validate_default"] is True
        assert DevOpsConfig.model_config["frozen"] is True

    @pytest.mark.parametrize("key", ["host", "port", "unknown"])
    def test_rejects_unknown_keys(self, key: str) -> None:
        with pytest.raises(ValidationError):
            DevOpsConfig.model_validate({key: 1})

    def test_round_trip(self) -> None:
        config = DevOpsConfig()
        assert DevOpsConfig.model_validate(config.model_dump()) == config
        assert DevOpsConfig.model_validate_json(config.model_dump_json()) == config

    def test_assigning_an_attribute_is_refused(self) -> None:
        config = DevOpsConfig()
        with pytest.raises(ValidationError):
            config.port = 8000  # type: ignore[attr-defined]

    def test_the_store_defaults_to_the_default_store_config(self) -> None:
        assert DevOpsConfig().store == StoreConfig()

    def test_the_store_is_a_field_of_the_model(self) -> None:
        assert "store" in DevOpsConfig.model_fields

    def test_a_store_mapping_is_accepted(self) -> None:
        config = DevOpsConfig(store={"runs_path": "var/runs.jsonl"})
        assert config.store.runs_path == "var/runs.jsonl"
        assert config.store.audit_path == StoreConfig().audit_path

    def test_a_store_config_is_accepted(self) -> None:
        store = StoreConfig(audit_path="var/audit.jsonl")
        assert DevOpsConfig(store=store).store == store

    def test_a_none_store_becomes_the_default(self) -> None:
        values: Dict[str, JsonValue] = {"store": None}
        assert DevOpsConfig(**values).store == StoreConfig()

    @pytest.mark.parametrize("value", ["data", ["data"], 12])
    def test_a_store_that_is_not_a_mapping_is_refused(self, value: JsonValue) -> None:
        values: Dict[str, JsonValue] = {"store": value}
        with pytest.raises(SEDevOpsConfigInvalidStore) as raised:
            DevOpsConfig(**values)
        assert isinstance(raised.value, SEInvalidDevOpsConfigException)

    def test_the_request_status_defaults_to_the_default_request_status_config(self) -> None:
        assert DevOpsConfig().request_status == RequestStatusConfig()

    def test_a_request_status_mapping_is_accepted(self) -> None:
        config = DevOpsConfig(request_status={"vote_threshold": 10})
        assert config.request_status.vote_threshold == 10
        assert config.request_status.studied_label == RequestStatusConfig().studied_label

    def test_a_request_status_config_is_accepted(self) -> None:
        request_status = RequestStatusConfig(studied_label="seen")
        assert DevOpsConfig(request_status=request_status).request_status == request_status

    def test_a_none_request_status_becomes_the_default(self) -> None:
        values: Dict[str, JsonValue] = {"request_status": None}
        assert DevOpsConfig(**values).request_status == RequestStatusConfig()

    @pytest.mark.parametrize("value", ["data", ["data"], 12])
    def test_a_request_status_that_is_not_a_mapping_is_refused(self, value: JsonValue) -> None:
        values: Dict[str, JsonValue] = {"request_status": value}
        with pytest.raises(SEDevOpsConfigInvalidRequestStatus) as raised:
            DevOpsConfig(**values)
        assert isinstance(raised.value, SEInvalidDevOpsConfigException)

    def test_the_vulnerability_cases_default_to_the_default_vulnerability_case_config(self) -> None:
        assert DevOpsConfig().vulnerability_cases == VulnerabilityCaseConfig()

    def test_a_vulnerability_cases_mapping_is_accepted(self) -> None:
        config = DevOpsConfig(vulnerability_cases={"disclosure_delay_days": 60})
        assert config.vulnerability_cases.disclosure_delay_days == 60
        assert config.vulnerability_cases.alert_before_h == VulnerabilityCaseConfig().alert_before_h

    def test_a_vulnerability_case_config_is_accepted(self) -> None:
        cases = VulnerabilityCaseConfig(alert_before_h=24)
        assert DevOpsConfig(vulnerability_cases=cases).vulnerability_cases == cases

    def test_a_none_vulnerability_cases_becomes_the_default(self) -> None:
        values: Dict[str, JsonValue] = {"vulnerability_cases": None}
        assert DevOpsConfig(**values).vulnerability_cases == VulnerabilityCaseConfig()

    @pytest.mark.parametrize("value", ["data", ["data"], 12])
    def test_vulnerability_cases_that_are_not_a_mapping_are_refused(self, value: JsonValue) -> None:
        values: Dict[str, JsonValue] = {"vulnerability_cases": value}
        with pytest.raises(SEDevOpsConfigInvalidVulnerabilityCases) as raised:
            DevOpsConfig(**values)
        assert isinstance(raised.value, SEInvalidDevOpsConfigException)

from __future__ import annotations

from typing import Dict

import pytest
from pydantic import JsonValue, ValidationError

from erp_models.configuration.copy.copies import CopiesConfig
from erp_models.configuration.github.app import GithubAppConfig
from erp_models.configuration.github.vulnerability_case import (
    VulnerabilityCaseConfig,
)
from erp_models.configuration.platform.database_choice import DatabaseChoice
from erp_models.configuration.platform.devops import DevOpsConfig
from erp_models.configuration.platform.exceptions.devops_config_exceptions import (
    SEDevOpsConfigInvalidRequestStatus,
    SEDevOpsConfigInvalidVulnerabilityCases,
    SEInvalidDevOpsConfigException,
)
from erp_models.configuration.request.intake import IntakeConfig
from erp_models.configuration.request.status import RequestStatusConfig


class TestDevOpsConfig:
    """The tests of ``DevOpsConfig``."""

    def test_defaults(self) -> None:
        """Check that the default intake, GitHub and copies sections are those of their own defaults."""
        config = DevOpsConfig()
        assert config.intake == IntakeConfig()
        assert config.github == GithubAppConfig()
        assert config.copies == CopiesConfig()

    def test_the_fields_are_the_nine_sections_of_the_service(self) -> None:
        """Check that the fields of the model are exactly the nine sections it declares."""
        assert set(DevOpsConfig.model_fields) == {
            "intake",
            "github",
            "triage_targets",
            "database",
            "copies",
            "budgets",
            "quality",
            "request_status",
            "vulnerability_cases",
        }

    def test_the_copies_section_round_trips(self) -> None:
        """Check that a copies mapping builds a ``CopiesConfig`` that is rebuilt from its dictionary."""
        config = DevOpsConfig(copies={"masking_catalog_path": "var/m.yaml"})
        assert config.copies == CopiesConfig(masking_catalog_path="var/m.yaml")
        assert DevOpsConfig.model_validate(config.model_dump()) == config

    @pytest.mark.parametrize("name", ["host", "port"])
    def test_the_address_and_the_port_are_uvicorns_not_the_services(self, name: str) -> None:
        """Check that the model has no ``host`` and no ``port`` field.

        Args:
            name (str): The name of the field.
        """
        assert name not in DevOpsConfig.model_fields

    def test_an_empty_mapping_builds_the_defaults(self) -> None:
        """Check that an empty mapping builds the default configuration."""
        assert DevOpsConfig.model_validate({}) == DevOpsConfig()

    def test_the_model_is_strict_and_frozen(self) -> None:
        """Check that the model forbids extra keys, validates its defaults and is frozen."""
        assert DevOpsConfig.model_config["extra"] == "forbid"
        assert DevOpsConfig.model_config["validate_default"] is True
        assert DevOpsConfig.model_config["frozen"] is True

    @pytest.mark.parametrize("key", ["host", "port", "unknown"])
    def test_rejects_unknown_keys(self, key: str) -> None:
        """Check that ``host``, ``port`` and an unknown key are refused.

        Args:
            key (str): The key to give.
        """
        with pytest.raises(ValidationError):
            DevOpsConfig.model_validate({key: 1})

    def test_round_trip(self) -> None:
        """Check that the configuration is rebuilt equal from its dictionary and from its JSON."""
        config = DevOpsConfig()
        assert DevOpsConfig.model_validate(config.model_dump()) == config
        assert DevOpsConfig.model_validate_json(config.model_dump_json()) == config

    def test_assigning_an_attribute_is_refused(self) -> None:
        """Check that assigning an attribute of the frozen configuration raises a validation error."""
        config = DevOpsConfig()
        with pytest.raises(ValidationError):
            config.port = 8000  # type: ignore[attr-defined]

    def test_the_database_defaults_to_the_default_database_choice(self) -> None:
        """Check that the default ``database`` section is the default ``DatabaseChoice``."""
        assert DevOpsConfig().database == DatabaseChoice()

    def test_the_database_is_a_field_of_the_model(self) -> None:
        """Check that ``database`` is a field of the model."""
        assert "database" in DevOpsConfig.model_fields

    def test_the_database_is_a_database_choice_naming_devops(self) -> None:
        """Check that the default ``database`` is a ``DatabaseChoice`` and names the ``devops`` database."""
        database = DevOpsConfig().database
        assert isinstance(database, DatabaseChoice)
        assert database.name == "devops"

    def test_the_store_section_is_gone(self) -> None:
        """Check that ``store`` is no field of the model."""
        assert "store" not in DevOpsConfig.model_fields

    def test_a_store_key_is_refused_as_unknown(self) -> None:
        """Check that a ``store`` key is refused as an unknown key."""
        with pytest.raises(ValidationError):
            DevOpsConfig.model_validate({"store": {"runs_path": "var/runs.jsonl"}})

    def test_a_database_mapping_is_accepted(self) -> None:
        """Check that a database mapping is read into a ``DatabaseChoice``, with the other field at its default."""
        config = DevOpsConfig(database={"host": "db.internal"})
        assert config.database.host == "db.internal"
        assert config.database.name == DatabaseChoice().name

    def test_a_database_choice_is_accepted(self) -> None:
        """Check that a ready ``DatabaseChoice`` is kept as it is."""
        database = DatabaseChoice(name="outbox")
        assert DevOpsConfig(database=database).database == database

    def test_a_none_database_becomes_the_default(self) -> None:
        """Check that a ``None`` database gives the default ``DatabaseChoice``."""
        values: Dict[str, JsonValue] = {"database": None}
        assert DevOpsConfig(**values).database == DatabaseChoice()

    @pytest.mark.parametrize("key", ["port", "pool_size", "owner_user"])
    def test_a_database_key_of_the_old_configuration_is_refused(self, key: str) -> None:
        """Check that a key that only ``DatabaseConfig`` has is refused in the ``database`` section.

        Args:
            key (str): The key to give.
        """
        with pytest.raises(ValidationError):
            DevOpsConfig(database={key: 1})

    @pytest.mark.parametrize("value", ["data", ["data"], 12])
    def test_a_database_that_is_not_a_mapping_is_refused(self, value: JsonValue) -> None:
        """Check that a database that is not a mapping raises an exception of the model family.

        Args:
            value (JsonValue): The value that is not a mapping.
        """
        values: Dict[str, JsonValue] = {"database": value}
        with pytest.raises(SEInvalidDevOpsConfigException):
            DevOpsConfig(**values)

    def test_the_request_status_defaults_to_the_default_request_status_config(self) -> None:
        """Check that the default ``request_status`` section is the default ``RequestStatusConfig``."""
        assert DevOpsConfig().request_status == RequestStatusConfig()

    def test_a_request_status_mapping_is_accepted(self) -> None:
        """Check that a request status mapping is read, with the threshold given and the other fields at default."""
        config = DevOpsConfig(request_status={"vote_threshold": 10})
        assert config.request_status.vote_threshold == 10
        assert config.request_status.studied_label == RequestStatusConfig().studied_label

    def test_a_request_status_config_is_accepted(self) -> None:
        """Check that a ready ``RequestStatusConfig`` is kept as it is."""
        request_status = RequestStatusConfig(studied_label="seen")
        assert DevOpsConfig(request_status=request_status).request_status == request_status

    def test_a_none_request_status_becomes_the_default(self) -> None:
        """Check that a ``None`` request status gives the default ``RequestStatusConfig``."""
        values: Dict[str, JsonValue] = {"request_status": None}
        assert DevOpsConfig(**values).request_status == RequestStatusConfig()

    @pytest.mark.parametrize("value", ["data", ["data"], 12])
    def test_a_request_status_that_is_not_a_mapping_is_refused(self, value: JsonValue) -> None:
        """Check that a request status that is not a mapping raises the exception of its field, of the model family.

        Args:
            value (JsonValue): The value that is not a mapping.
        """
        values: Dict[str, JsonValue] = {"request_status": value}
        with pytest.raises(SEDevOpsConfigInvalidRequestStatus) as raised:
            DevOpsConfig(**values)
        assert isinstance(raised.value, SEInvalidDevOpsConfigException)

    def test_the_vulnerability_cases_default_to_the_default_vulnerability_case_config(self) -> None:
        """Check that the default ``vulnerability_cases`` section is the default ``VulnerabilityCaseConfig``."""
        assert DevOpsConfig().vulnerability_cases == VulnerabilityCaseConfig()

    def test_a_vulnerability_cases_mapping_is_accepted(self) -> None:
        """Check that a vulnerability cases mapping is read, with the delay given and the other fields at default."""
        config = DevOpsConfig(vulnerability_cases={"disclosure_delay_days": 60})
        assert config.vulnerability_cases.disclosure_delay_days == 60
        assert config.vulnerability_cases.alert_before_h == VulnerabilityCaseConfig().alert_before_h

    def test_a_vulnerability_case_config_is_accepted(self) -> None:
        """Check that a ready ``VulnerabilityCaseConfig`` is kept as it is."""
        cases = VulnerabilityCaseConfig(alert_before_h=24)
        assert DevOpsConfig(vulnerability_cases=cases).vulnerability_cases == cases

    def test_a_none_vulnerability_cases_becomes_the_default(self) -> None:
        """Check that a ``None`` vulnerability cases section gives the default ``VulnerabilityCaseConfig``."""
        values: Dict[str, JsonValue] = {"vulnerability_cases": None}
        assert DevOpsConfig(**values).vulnerability_cases == VulnerabilityCaseConfig()

    @pytest.mark.parametrize("value", ["data", ["data"], 12])
    def test_vulnerability_cases_that_are_not_a_mapping_are_refused(self, value: JsonValue) -> None:
        """Check that vulnerability cases that are not a mapping raise the exception of their field.

        Args:
            value (JsonValue): The value that is not a mapping.
        """
        values: Dict[str, JsonValue] = {"vulnerability_cases": value}
        with pytest.raises(SEDevOpsConfigInvalidVulnerabilityCases) as raised:
            DevOpsConfig(**values)
        assert isinstance(raised.value, SEInvalidDevOpsConfigException)

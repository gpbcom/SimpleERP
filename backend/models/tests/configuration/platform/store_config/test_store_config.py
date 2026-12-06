from __future__ import annotations

from typing import Dict, Type

import pytest
from pydantic import JsonValue, ValidationError

from erp_models.configuration.platform.store_config.exceptions import (
    SEInvalidStoreConfigException,
    SEStoreConfigInvalidAuditPath,
    SEStoreConfigInvalidRightsPath,
    SEStoreConfigInvalidRunsPath,
)
from erp_models.configuration.platform.store_config.store_config import StoreConfig


class TestStoreConfig:
    def test_defaults(self) -> None:
        config = StoreConfig()
        assert config.runs_path == "data/agent_runs.jsonl"
        assert config.rights_path == "data/agent_rights.jsonl"
        assert config.audit_path == "data/audit.jsonl"

    def test_the_model_is_strict_and_validates_its_defaults(self) -> None:
        assert StoreConfig.model_config["extra"] == "forbid"
        assert StoreConfig.model_config["validate_default"] is True

    def test_full_valid_construction(self) -> None:
        config = StoreConfig(runs_path="var/runs.jsonl", rights_path="var/rights.jsonl", audit_path="var/audit.jsonl")
        assert config.runs_path == "var/runs.jsonl"
        assert config.rights_path == "var/rights.jsonl"
        assert config.audit_path == "var/audit.jsonl"

    def test_a_path_is_stripped(self) -> None:
        assert StoreConfig(runs_path="  var/runs.jsonl \n").runs_path == "var/runs.jsonl"

    @pytest.mark.parametrize("name", ["runs_path", "rights_path", "audit_path"])
    def test_none_becomes_the_default(self, name: str) -> None:
        values: Dict[str, JsonValue] = {name: None}
        assert getattr(StoreConfig(**values), name) == getattr(StoreConfig(), name)

    @pytest.mark.parametrize(
        ("name", "value", "error"),
        [
            ("runs_path", "", SEStoreConfigInvalidRunsPath),
            ("runs_path", "   ", SEStoreConfigInvalidRunsPath),
            ("runs_path", 12, SEStoreConfigInvalidRunsPath),
            ("runs_path", True, SEStoreConfigInvalidRunsPath),
            ("runs_path", ["runs.jsonl"], SEStoreConfigInvalidRunsPath),
            ("runs_path", "data/runs.json", SEStoreConfigInvalidRunsPath),
            ("runs_path", "data/runs", SEStoreConfigInvalidRunsPath),
            ("rights_path", "", SEStoreConfigInvalidRightsPath),
            ("rights_path", "   ", SEStoreConfigInvalidRightsPath),
            ("rights_path", 12, SEStoreConfigInvalidRightsPath),
            ("rights_path", True, SEStoreConfigInvalidRightsPath),
            ("rights_path", ["rights.jsonl"], SEStoreConfigInvalidRightsPath),
            ("rights_path", "data/rights.csv", SEStoreConfigInvalidRightsPath),
            ("audit_path", "", SEStoreConfigInvalidAuditPath),
            ("audit_path", "   ", SEStoreConfigInvalidAuditPath),
            ("audit_path", 12, SEStoreConfigInvalidAuditPath),
            ("audit_path", True, SEStoreConfigInvalidAuditPath),
            ("audit_path", ["audit.jsonl"], SEStoreConfigInvalidAuditPath),
            ("audit_path", "data/audit.jsonl.bak", SEStoreConfigInvalidAuditPath),
        ],
    )
    def test_rejects_bad_values(self, name: str, value: JsonValue, error: Type[Exception]) -> None:
        values: Dict[str, JsonValue] = {name: value}
        with pytest.raises(error) as raised:
            StoreConfig(**values)
        assert isinstance(raised.value, SEInvalidStoreConfigException)

    @pytest.mark.parametrize(
        ("values", "error"),
        [
            ({"rights_path": "data/agent_runs.jsonl"}, SEStoreConfigInvalidRightsPath),
            ({"audit_path": "data/agent_runs.jsonl"}, SEStoreConfigInvalidAuditPath),
            ({"audit_path": "data/agent_rights.jsonl"}, SEStoreConfigInvalidAuditPath),
            (
                {"runs_path": "a.jsonl", "rights_path": "a.jsonl", "audit_path": "a.jsonl"},
                SEStoreConfigInvalidRightsPath,
            ),
            ({"rights_path": " data/agent_runs.jsonl "}, SEStoreConfigInvalidRightsPath),
        ],
    )
    def test_two_equal_paths_raise_the_exception_of_the_later_field(
        self, values: Dict[str, JsonValue], error: Type[Exception]
    ) -> None:
        with pytest.raises(error):
            StoreConfig(**values)

    def test_the_field_exceptions_subclass_the_base(self) -> None:
        for error in (SEStoreConfigInvalidRunsPath, SEStoreConfigInvalidRightsPath, SEStoreConfigInvalidAuditPath):
            assert issubclass(error, SEInvalidStoreConfigException)

    def test_rejects_unknown_keys(self) -> None:
        values: Dict[str, JsonValue] = {"unknown": 1}
        with pytest.raises(ValidationError):
            StoreConfig(**values)

    def test_round_trip(self) -> None:
        config = StoreConfig(runs_path="var/runs.jsonl")
        assert StoreConfig.model_validate(config.model_dump()) == config
        assert StoreConfig.model_validate_json(config.model_dump_json()) == config

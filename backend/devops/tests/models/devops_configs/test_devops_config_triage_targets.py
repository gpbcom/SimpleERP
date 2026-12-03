from __future__ import annotations

from typing import Dict, Type

import pytest
from pydantic import JsonValue, ValidationError

from erp_devops.models.devops_configs.devops_config import DevopsConfig
from erp_devops.models.devops_configs.exceptions.devops_config_exceptions import (
    SEDevopsConfigInvalidTriageTargets,
    SEInvalidDevopsConfigException,
)
from erp_devops.models.triage_targets.exceptions.triage_target_exceptions import SETriageTargetInvalidAcknowledgeWithinH
from erp_devops.models.triage_targets_configs.triage_targets_config import TriageTargetsConfig


class TestDevopsConfigTriageTargets:
    def test_defaults(self) -> None:
        assert DevopsConfig().triage_targets == TriageTargetsConfig()

    def test_the_triage_targets_are_a_field_of_the_model(self) -> None:
        assert "triage_targets" in DevopsConfig.model_fields

    def test_a_mapping_is_accepted(self) -> None:
        config = DevopsConfig(triage_targets={"critical": {"acknowledge_within_h": 2, "resolve_within_h": 24}})
        assert config.triage_targets.critical.acknowledge_within_h == 2
        assert config.triage_targets.critical.resolve_within_h == 24
        assert config.triage_targets.high == TriageTargetsConfig().high

    def test_a_triage_targets_config_is_accepted(self) -> None:
        targets = TriageTargetsConfig()
        assert DevopsConfig(triage_targets=targets).triage_targets == targets

    def test_none_becomes_the_default(self) -> None:
        values: Dict[str, JsonValue] = {"triage_targets": None}
        assert DevopsConfig(**values).triage_targets == TriageTargetsConfig()

    @pytest.mark.parametrize("value", ["critical", 12, True, 1.5, ["critical"]])
    def test_rejects_bad_values(self, value: JsonValue) -> None:
        values: Dict[str, JsonValue] = {"triage_targets": value}
        with pytest.raises(SEDevopsConfigInvalidTriageTargets) as raised:
            DevopsConfig(**values)
        assert isinstance(raised.value, SEInvalidDevopsConfigException)

    @pytest.mark.parametrize("value", [0, -1, "4", True])
    def test_a_nested_bad_value_raises_the_triage_target_exception(self, value: JsonValue) -> None:
        values: Dict[str, JsonValue] = {"triage_targets": {"critical": {"acknowledge_within_h": value}}}
        error: Type[Exception] = SETriageTargetInvalidAcknowledgeWithinH
        with pytest.raises(error):
            DevopsConfig(**values)

    def test_rejects_unknown_keys(self) -> None:
        with pytest.raises(ValidationError):
            DevopsConfig.model_validate({"unknown": 1})

    def test_rejects_an_unknown_severity(self) -> None:
        with pytest.raises(ValidationError):
            DevopsConfig.model_validate({"triage_targets": {"urgent": {}}})

    def test_round_trip(self) -> None:
        config = DevopsConfig(triage_targets={"critical": {"acknowledge_within_h": 2, "resolve_within_h": 24}})
        assert DevopsConfig.model_validate(config.model_dump()) == config
        assert DevopsConfig.model_validate_json(config.model_dump_json()) == config

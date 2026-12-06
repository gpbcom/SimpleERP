from __future__ import annotations

from typing import Dict

import pytest
from pydantic import JsonValue, ValidationError

from erp_models.configuration.request.triage_target.exceptions.triage_target_exceptions import (
    SETriageTargetAmbiguousResolution,
    SETriageTargetInvalidResolveWithinH,
)
from erp_models.configuration.request.triage_target.triage_target import TriageTarget
from erp_models.configuration.request.triage_targets_config.exceptions.triage_targets_config_exceptions import (
    SEInvalidTriageTargetsConfigException,
    SETriageTargetsConfigInvalidCritical,
    SETriageTargetsConfigInvalidHigh,
    SETriageTargetsConfigInvalidLow,
    SETriageTargetsConfigInvalidNormal,
)
from erp_models.configuration.request.triage_targets_config.triage_targets_config import TriageTargetsConfig


class TestTriageTargetsConfig:
    def test_defaults(self) -> None:
        config = TriageTargetsConfig()
        assert config.critical == TriageTarget(
            acknowledge_within_h=4, resolve_within_h=48, resolve_at_next_release=False
        )
        assert config.high == TriageTarget(acknowledge_within_h=24, resolve_within_h=240, resolve_at_next_release=False)
        assert config.normal == TriageTarget(
            acknowledge_within_h=120, resolve_within_h=None, resolve_at_next_release=True
        )
        assert config.low == TriageTarget(
            acknowledge_within_h=None, resolve_within_h=None, resolve_at_next_release=True
        )

    def test_it_refuses_unknown_keys_validates_defaults_and_is_frozen(self) -> None:
        assert TriageTargetsConfig.model_config.get("extra") == "forbid"
        assert TriageTargetsConfig.model_config.get("validate_default") is True
        assert TriageTargetsConfig.model_config.get("frozen") is True

    def test_full_valid_construction(self) -> None:
        config = TriageTargetsConfig(
            critical=TriageTarget(acknowledge_within_h=2, resolve_within_h=24, resolve_at_next_release=False),
            high={"acknowledge_within_h": 12, "resolve_within_h": 120, "resolve_at_next_release": False},
            normal={"acknowledge_within_h": 60},
            low={"resolve_at_next_release": True},
        )
        assert config.critical.acknowledge_within_h == 2
        assert config.high.resolve_within_h == 120
        assert config.normal.acknowledge_within_h == 60
        assert config.normal.resolve_at_next_release is True
        assert config.low.acknowledge_within_h is None

    @pytest.mark.parametrize("name", ["critical", "high", "normal", "low"])
    def test_none_becomes_the_default(self, name: str) -> None:
        config = TriageTargetsConfig.model_validate({name: None})
        assert getattr(config, name) == TriageTargetsConfig.model_fields[name].get_default(call_default_factory=True)

    @pytest.mark.parametrize(
        ("name", "value", "error"),
        [
            ("critical", 4, SETriageTargetsConfigInvalidCritical),
            ("critical", "4 hours", SETriageTargetsConfigInvalidCritical),
            ("critical", [4, 48], SETriageTargetsConfigInvalidCritical),
            ("critical", True, SETriageTargetsConfigInvalidCritical),
            ("high", 24, SETriageTargetsConfigInvalidHigh),
            ("high", "1 day", SETriageTargetsConfigInvalidHigh),
            ("high", [24], SETriageTargetsConfigInvalidHigh),
            ("normal", 120, SETriageTargetsConfigInvalidNormal),
            ("normal", "5 days", SETriageTargetsConfigInvalidNormal),
            ("normal", False, SETriageTargetsConfigInvalidNormal),
            ("low", 0, SETriageTargetsConfigInvalidLow),
            ("low", "next release", SETriageTargetsConfigInvalidLow),
            ("low", [], SETriageTargetsConfigInvalidLow),
        ],
    )
    def test_rejects_bad_values(self, name: str, value: JsonValue, error: type[Exception]) -> None:
        with pytest.raises(error):
            TriageTargetsConfig.model_validate({name: value})

    @pytest.mark.parametrize(
        "error",
        [
            SETriageTargetsConfigInvalidCritical,
            SETriageTargetsConfigInvalidHigh,
            SETriageTargetsConfigInvalidNormal,
            SETriageTargetsConfigInvalidLow,
        ],
    )
    def test_the_field_exceptions_share_the_model_base(self, error: type[Exception]) -> None:
        assert issubclass(error, SEInvalidTriageTargetsConfigException)

    @pytest.mark.parametrize("name", ["critical", "high", "normal", "low"])
    def test_a_bad_nested_value_raises_the_triage_target_exception(self, name: str) -> None:
        with pytest.raises(SETriageTargetInvalidResolveWithinH):
            TriageTargetsConfig.model_validate({name: {"resolve_within_h": 0}})

    def test_a_nested_ambiguous_resolution_is_refused(self) -> None:
        with pytest.raises(SETriageTargetAmbiguousResolution):
            TriageTargetsConfig.model_validate({"critical": {"resolve_within_h": 48, "resolve_at_next_release": True}})

    def test_rejects_unknown_keys(self) -> None:
        with pytest.raises(ValidationError):
            TriageTargetsConfig.model_validate({"unknown": 1})

    def test_round_trip(self) -> None:
        config = TriageTargetsConfig(
            critical=TriageTarget(acknowledge_within_h=2, resolve_within_h=24, resolve_at_next_release=False),
            low={"acknowledge_within_h": 240},
        )
        data: Dict[str, Dict[str, JsonValue]] = config.model_dump()
        assert TriageTargetsConfig.model_validate(data) == config
        assert TriageTargetsConfig.model_validate_json(config.model_dump_json()) == config

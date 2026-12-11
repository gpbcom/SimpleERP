from __future__ import annotations

# Standard library imports
from typing import Dict, Type

# Third-party imports
import pytest
from pydantic import JsonValue, ValidationError

# First-party imports
from erp_models.records.request.triage.exceptions import (
    SEInvalidTriageTimeLeftException,
    SETriageTimeLeftInvalidAcknowledgeLeftS,
    SETriageTimeLeftInvalidResolveLeftS,
)
from erp_models.records.request.triage.time_left import TriageTimeLeft


class TestTriageTimeLeft:
    def test_defaults(self) -> None:
        time_left = TriageTimeLeft()
        assert time_left.acknowledge_left_s is None
        assert time_left.resolve_left_s is None

    def test_full_valid_construction(self) -> None:
        time_left = TriageTimeLeft(acknowledge_left_s=3600, resolve_left_s=172800)
        assert time_left.acknowledge_left_s == 3600
        assert time_left.resolve_left_s == 172800

    @pytest.mark.parametrize("name", ["acknowledge_left_s", "resolve_left_s"])
    def test_none_becomes_the_default(self, name: str) -> None:
        values: Dict[str, JsonValue] = {name: None}
        assert getattr(TriageTimeLeft(**values), name) is None

    @pytest.mark.parametrize(
        ("name", "value", "error"),
        [
            ("acknowledge_left_s", True, SETriageTimeLeftInvalidAcknowledgeLeftS),
            ("acknowledge_left_s", "60", SETriageTimeLeftInvalidAcknowledgeLeftS),
            ("acknowledge_left_s", 1.5, SETriageTimeLeftInvalidAcknowledgeLeftS),
            ("acknowledge_left_s", [], SETriageTimeLeftInvalidAcknowledgeLeftS),
            ("resolve_left_s", True, SETriageTimeLeftInvalidResolveLeftS),
            ("resolve_left_s", "60", SETriageTimeLeftInvalidResolveLeftS),
            ("resolve_left_s", 1.5, SETriageTimeLeftInvalidResolveLeftS),
            ("resolve_left_s", {}, SETriageTimeLeftInvalidResolveLeftS),
        ],
    )
    def test_rejects_bad_values(self, name: str, value: JsonValue, error: Type[Exception]) -> None:
        values: Dict[str, JsonValue] = {name: value}
        with pytest.raises(error) as raised:
            TriageTimeLeft(**values)
        assert isinstance(raised.value, SEInvalidTriageTimeLeftException)

    @pytest.mark.parametrize("value", [-1, -86400, 0])
    def test_a_passed_target_or_zero_is_accepted(self, value: int) -> None:
        time_left = TriageTimeLeft(acknowledge_left_s=value, resolve_left_s=value)
        assert time_left.acknowledge_left_s == value
        assert time_left.resolve_left_s == value

    def test_rejects_unknown_keys(self) -> None:
        with pytest.raises(ValidationError):
            TriageTimeLeft.model_validate({"acknowledge_left_s": 1, "unknown": 1})

    def test_round_trip(self) -> None:
        time_left = TriageTimeLeft(acknowledge_left_s=-30, resolve_left_s=600)
        assert TriageTimeLeft.model_validate(time_left.model_dump()) == time_left
        assert TriageTimeLeft.model_validate_json(time_left.model_dump_json()) == time_left

    def test_a_time_left_cannot_be_changed(self) -> None:
        time_left = TriageTimeLeft(acknowledge_left_s=1)
        with pytest.raises(ValidationError):
            time_left.acknowledge_left_s = 2

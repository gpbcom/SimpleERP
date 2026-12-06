from __future__ import annotations

from typing import Dict, Optional, Union

import pytest
from pydantic import JsonValue, ValidationError

from erp_models.configuration.request.triage_target.exceptions.triage_target_exceptions import (
    SEInvalidTriageTargetException,
    SETriageTargetAcknowledgeAfterResolve,
    SETriageTargetAmbiguousResolution,
    SETriageTargetInvalidAcknowledgeWithinH,
    SETriageTargetInvalidResolveAtNextRelease,
    SETriageTargetInvalidResolveWithinH,
)
from erp_models.configuration.request.triage_target.triage_target import TriageTarget


class TestTriageTarget:
    def test_defaults(self) -> None:
        target = TriageTarget()
        assert target.acknowledge_within_h is None
        assert target.resolve_within_h is None
        assert target.resolve_at_next_release is True

    def test_it_refuses_unknown_keys_validates_defaults_and_is_frozen(self) -> None:
        assert TriageTarget.model_config.get("extra") == "forbid"
        assert TriageTarget.model_config.get("validate_default") is True
        assert TriageTarget.model_config.get("frozen") is True

    def test_the_bounds_are_one_hour(self) -> None:
        assert TriageTarget.ACKNOWLEDGE_WITHIN_H_MIN == 1
        assert TriageTarget.RESOLVE_WITHIN_H_MIN == 1

    def test_full_valid_construction(self) -> None:
        target = TriageTarget(acknowledge_within_h=4, resolve_within_h=48, resolve_at_next_release=False)
        assert target.acknowledge_within_h == 4
        assert target.resolve_within_h == 48
        assert target.resolve_at_next_release is False

    def test_the_next_release_target_is_valid(self) -> None:
        target = TriageTarget(acknowledge_within_h=120, resolve_at_next_release=True)
        assert target.resolve_within_h is None

    def test_a_time_target_alone_does_not_resolve_at_the_next_release(self) -> None:
        target = TriageTarget.model_validate({"acknowledge_within_h": 2, "resolve_within_h": 24})
        assert target.resolve_at_next_release is False

    def test_no_resolution_given_resolves_at_the_next_release(self) -> None:
        target = TriageTarget.model_validate({"acknowledge_within_h": 120})
        assert target.resolve_at_next_release is True

    @pytest.mark.parametrize("name", ["acknowledge_within_h", "resolve_within_h", "resolve_at_next_release"])
    def test_none_becomes_the_default(self, name: str) -> None:
        target = TriageTarget.model_validate({name: None})
        assert getattr(target, name) == TriageTarget.model_fields[name].get_default(call_default_factory=True)

    @pytest.mark.parametrize(
        ("name", "value", "error"),
        [
            ("acknowledge_within_h", 0, SETriageTargetInvalidAcknowledgeWithinH),
            ("acknowledge_within_h", -1, SETriageTargetInvalidAcknowledgeWithinH),
            ("acknowledge_within_h", True, SETriageTargetInvalidAcknowledgeWithinH),
            ("acknowledge_within_h", "4", SETriageTargetInvalidAcknowledgeWithinH),
            ("acknowledge_within_h", 1.5, SETriageTargetInvalidAcknowledgeWithinH),
            ("acknowledge_within_h", [4], SETriageTargetInvalidAcknowledgeWithinH),
            ("resolve_within_h", 0, SETriageTargetInvalidResolveWithinH),
            ("resolve_within_h", -5, SETriageTargetInvalidResolveWithinH),
            ("resolve_within_h", False, SETriageTargetInvalidResolveWithinH),
            ("resolve_within_h", "48", SETriageTargetInvalidResolveWithinH),
            ("resolve_within_h", 2.5, SETriageTargetInvalidResolveWithinH),
            ("resolve_at_next_release", 1, SETriageTargetInvalidResolveAtNextRelease),
            ("resolve_at_next_release", "true", SETriageTargetInvalidResolveAtNextRelease),
            ("resolve_at_next_release", [True], SETriageTargetInvalidResolveAtNextRelease),
        ],
    )
    def test_rejects_bad_values(self, name: str, value: JsonValue, error: type[Exception]) -> None:
        with pytest.raises(error):
            TriageTarget.model_validate({name: value})

    @pytest.mark.parametrize(
        "error",
        [
            SETriageTargetInvalidAcknowledgeWithinH,
            SETriageTargetInvalidResolveWithinH,
            SETriageTargetInvalidResolveAtNextRelease,
        ],
    )
    def test_the_field_exceptions_share_the_model_base(self, error: type[Exception]) -> None:
        assert issubclass(error, SEInvalidTriageTargetException)

    @pytest.mark.parametrize(
        "data",
        [
            {"resolve_within_h": 24, "resolve_at_next_release": True},
            {"resolve_within_h": None, "resolve_at_next_release": False},
        ],
    )
    def test_both_or_neither_resolution_is_ambiguous(self, data: Dict[str, Union[int, bool, None]]) -> None:
        with pytest.raises(SETriageTargetAmbiguousResolution):
            TriageTarget.model_validate(data)

    @pytest.mark.parametrize(("acknowledge", "resolve"), [(49, 48), (240, 24)])
    def test_acknowledging_after_the_resolution_is_refused(self, acknowledge: int, resolve: int) -> None:
        with pytest.raises(SETriageTargetAcknowledgeAfterResolve):
            TriageTarget(acknowledge_within_h=acknowledge, resolve_within_h=resolve, resolve_at_next_release=False)

    @pytest.mark.parametrize("acknowledge", [None, 1, 48])
    def test_acknowledging_up_to_the_resolution_is_accepted(self, acknowledge: Optional[int]) -> None:
        target = TriageTarget(acknowledge_within_h=acknowledge, resolve_within_h=48, resolve_at_next_release=False)
        assert target.acknowledge_within_h == acknowledge

    def test_the_model_is_frozen(self) -> None:
        target = TriageTarget()
        with pytest.raises(ValidationError):
            target.resolve_within_h = 3

    def test_rejects_unknown_keys(self) -> None:
        with pytest.raises(ValidationError):
            TriageTarget.model_validate({"unknown": 1})

    def test_round_trip(self) -> None:
        target = TriageTarget(acknowledge_within_h=24, resolve_within_h=240, resolve_at_next_release=False)
        data: Dict[str, Union[int, bool, None]] = target.model_dump()
        assert TriageTarget.model_validate(data) == target
        assert TriageTarget.model_validate_json(target.model_dump_json()) == target

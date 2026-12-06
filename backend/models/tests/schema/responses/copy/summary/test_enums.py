from __future__ import annotations

from enum import StrEnum

import pytest

from erp_models.schema.responses.copy.summary.enums import CopyState


class TestEnums:
    def test_copy_state_is_a_string_enum(self) -> None:
        assert issubclass(CopyState, StrEnum)

    def test_copy_state_has_exactly_its_members_and_values(self) -> None:
        assert {member.name: member.value for member in CopyState} == {
            "REFRESHING": "refreshing",
            "READY": "ready",
            "HELD_FOR_PERSON": "held-for-person",
            "FAILED": "failed",
        }

    @pytest.mark.parametrize("name", ["REFRESHING", "READY", "HELD_FOR_PERSON", "FAILED"])
    def test_a_copy_state_value_finds_its_member(self, name: str) -> None:
        assert CopyState(name.lower().replace("_", "-")) is CopyState[name]
        assert CopyState[name] == name.lower().replace("_", "-")

    @pytest.mark.parametrize("value", ["Ready", "", "unknown"])
    def test_an_unknown_copy_state_is_refused(self, value: str) -> None:
        with pytest.raises(ValueError, match="is not a valid"):
            CopyState(value)

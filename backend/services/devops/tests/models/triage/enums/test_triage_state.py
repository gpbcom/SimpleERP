from __future__ import annotations

from enum import StrEnum

import pytest

from erp_devops.models.triage.enums import TriageState


class TestTriageState:
    def test_it_is_a_string_enum(self) -> None:
        assert issubclass(TriageState, StrEnum)

    def test_it_has_exactly_the_specified_members(self) -> None:
        assert [member.name for member in TriageState] == ["ON_TIME", "LATE"]

    @pytest.mark.parametrize(("name", "value"), [("ON_TIME", "on_time"), ("LATE", "late")])
    def test_each_member_has_its_value(self, name: str, value: str) -> None:
        assert TriageState[name].value == value
        assert TriageState[name] == value

    @pytest.mark.parametrize(("value", "name"), [("on_time", "ON_TIME"), ("late", "LATE")])
    def test_a_value_builds_its_member(self, value: str, name: str) -> None:
        assert TriageState(value) is TriageState[name]

    @pytest.mark.parametrize("value", ["unknown", "", "LATE", "on-time"])
    def test_an_unknown_value_is_refused(self, value: str) -> None:
        with pytest.raises(ValueError, match="is not a valid"):
            TriageState(value)

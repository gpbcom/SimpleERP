from __future__ import annotations

from enum import StrEnum

import pytest

from erp_devops.models.triage.enums import TriageStage


class TestTriageStage:
    def test_it_is_a_string_enum(self) -> None:
        assert issubclass(TriageStage, StrEnum)

    def test_it_has_exactly_the_specified_members(self) -> None:
        assert [member.name for member in TriageStage] == ["TRIAGED", "ACKNOWLEDGED", "RESOLVED"]

    @pytest.mark.parametrize(
        ("name", "value"),
        [("TRIAGED", "triaged"), ("ACKNOWLEDGED", "acknowledged"), ("RESOLVED", "resolved")],
    )
    def test_each_member_has_its_value(self, name: str, value: str) -> None:
        assert TriageStage[name].value == value
        assert TriageStage[name] == value

    @pytest.mark.parametrize(
        ("value", "name"),
        [("triaged", "TRIAGED"), ("acknowledged", "ACKNOWLEDGED"), ("resolved", "RESOLVED")],
    )
    def test_a_value_builds_its_member(self, value: str, name: str) -> None:
        assert TriageStage(value) is TriageStage[name]

    @pytest.mark.parametrize("value", ["unknown", "", "TRIAGED", "late"])
    def test_an_unknown_value_is_refused(self, value: str) -> None:
        with pytest.raises(ValueError, match="is not a valid"):
            TriageStage(value)

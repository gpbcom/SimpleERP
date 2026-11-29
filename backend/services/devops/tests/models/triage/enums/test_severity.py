from __future__ import annotations

from enum import StrEnum

import pytest

from erp_devops.models.triage.enums import Severity


class TestSeverity:
    def test_it_is_a_string_enum(self) -> None:
        assert issubclass(Severity, StrEnum)

    def test_it_has_exactly_the_specified_members(self) -> None:
        assert [member.name for member in Severity] == ["CRITICAL", "HIGH", "NORMAL", "LOW"]

    @pytest.mark.parametrize(
        ("name", "value"),
        [("CRITICAL", "critical"), ("HIGH", "high"), ("NORMAL", "normal"), ("LOW", "low")],
    )
    def test_each_member_has_its_value(self, name: str, value: str) -> None:
        assert Severity[name].value == value
        assert Severity[name] == value

    @pytest.mark.parametrize(
        ("value", "name"),
        [("critical", "CRITICAL"), ("high", "HIGH"), ("normal", "NORMAL"), ("low", "LOW")],
    )
    def test_a_value_builds_its_member(self, value: str, name: str) -> None:
        assert Severity(value) is Severity[name]

    @pytest.mark.parametrize("value", ["unknown", "", "CRITICAL", "urgent"])
    def test_an_unknown_value_is_refused(self, value: str) -> None:
        with pytest.raises(ValueError, match="is not a valid"):
            Severity(value)

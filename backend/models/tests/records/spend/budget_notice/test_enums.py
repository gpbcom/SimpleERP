from __future__ import annotations

from enum import StrEnum

import pytest

from erp_models.records.spend.budget_notice.enums import BudgetNoticeKind


class TestEnums:
    def test_the_enum_is_a_string_enum(self) -> None:
        assert issubclass(BudgetNoticeKind, StrEnum)

    def test_the_enum_has_exactly_its_members_and_values(self) -> None:
        assert {member.name: member.value for member in BudgetNoticeKind} == {
            "WARNING": "warning",
            "REACHED": "reached",
        }

    @pytest.mark.parametrize("value", ["warning", "reached"])
    def test_a_value_finds_its_member(self, value: str) -> None:
        assert BudgetNoticeKind(value) == value

    @pytest.mark.parametrize("value", ["stopped", ""])
    def test_an_unknown_value_is_refused(self, value: str) -> None:
        with pytest.raises(ValueError, match="is not a valid"):
            BudgetNoticeKind(value)

    def test_the_values_are_unique(self) -> None:
        values = [member.value for member in BudgetNoticeKind]
        assert len(values) == len(set(values))

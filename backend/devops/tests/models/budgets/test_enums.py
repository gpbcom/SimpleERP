from __future__ import annotations

from enum import StrEnum
from typing import Dict, Type

import pytest

from erp_devops.models.budgets.enums import AdmissionDecision, BudgetNoticeKind, BudgetState


class TestEnums:
    @pytest.mark.parametrize("enum", [AdmissionDecision, BudgetNoticeKind, BudgetState])
    def test_every_enum_is_a_string_enum(self, enum: Type[StrEnum]) -> None:
        assert issubclass(enum, StrEnum)

    @pytest.mark.parametrize(
        ("enum", "expected"),
        [
            (AdmissionDecision, {"ALLOWED": "allowed", "STOPPED": "stopped"}),
            (BudgetNoticeKind, {"WARNING": "warning", "REACHED": "reached"}),
            (BudgetState, {"WITHIN": "within", "WARNED": "warned", "REACHED": "reached"}),
        ],
    )
    def test_every_enum_has_exactly_its_members_and_values(self, enum: Type[StrEnum], expected: Dict[str, str]) -> None:
        assert {member.name: member.value for member in enum} == expected

    @pytest.mark.parametrize(
        ("enum", "value"),
        [
            (AdmissionDecision, "allowed"),
            (AdmissionDecision, "stopped"),
            (BudgetNoticeKind, "warning"),
            (BudgetNoticeKind, "reached"),
            (BudgetState, "within"),
            (BudgetState, "warned"),
            (BudgetState, "reached"),
        ],
    )
    def test_a_value_finds_its_member(self, enum: Type[StrEnum], value: str) -> None:
        assert enum(value) == value

    @pytest.mark.parametrize(
        ("enum", "value"),
        [
            (AdmissionDecision, "denied"),
            (AdmissionDecision, "Allowed"),
            (BudgetNoticeKind, "stopped"),
            (BudgetNoticeKind, ""),
            (BudgetState, "over"),
            (BudgetState, ""),
        ],
    )
    def test_an_unknown_value_is_refused(self, enum: Type[StrEnum], value: str) -> None:
        with pytest.raises(ValueError, match="is not a valid"):
            enum(value)

    @pytest.mark.parametrize("enum", [AdmissionDecision, BudgetNoticeKind, BudgetState])
    def test_the_values_are_unique(self, enum: Type[StrEnum]) -> None:
        values = [member.value for member in enum]
        assert len(values) == len(set(values))

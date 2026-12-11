from __future__ import annotations

from enum import StrEnum
from pathlib import Path
from typing import Dict, List, Type

import pytest

from erp_models.records.request.triage.enums import TriageState
from erp_models.schema.requests.github.read import enums
from erp_models.schema.requests.github.read.enums import FeatureState, ReadView, TicketState, TriageSeverity


class TestEnums:
    def test_the_module_is_one_file(self) -> None:
        assert Path(enums.__file__).name == "enums.py"

    @pytest.mark.parametrize(
        "enum",
        [
            FeatureState,
            ReadView,
            TicketState,
            TriageSeverity,
            TriageState,
        ],
    )
    def test_every_enum_is_a_string_enum(self, enum: Type[StrEnum]) -> None:
        assert issubclass(enum, StrEnum)

    @pytest.mark.parametrize(
        ("enum", "expected"),
        [
            (FeatureState, {"ACTIVE": "active"}),
            (
                ReadView,
                {
                    "ALL": "all",
                    "NEEDS_ATTENTION": "needs-attention",
                    "OPEN": "open",
                    "OPEN_COUNTED": "open-counted",
                    "RECENTLY_CHANGED": "recently-changed",
                },
            ),
            (TicketState, {"OPEN": "open", "LATE": "late", "FLAGGED": "flagged"}),
            (TriageSeverity, {"CRITICAL": "critical", "HIGH": "high", "NORMAL": "normal", "LOW": "low"}),
            (TriageState, {"ON_TIME": "on-time", "LATE": "late"}),
        ],
    )
    def test_every_enum_has_exactly_its_members_and_values(self, enum: Type[StrEnum], expected: Dict[str, str]) -> None:
        assert {member.name: member.value for member in enum} == expected

    @pytest.mark.parametrize(
        ("enum", "name", "value"),
        [
            (FeatureState, "ACTIVE", "active"),
            (ReadView, "ALL", "all"),
            (ReadView, "NEEDS_ATTENTION", "needs-attention"),
            (ReadView, "OPEN", "open"),
            (ReadView, "OPEN_COUNTED", "open-counted"),
            (ReadView, "RECENTLY_CHANGED", "recently-changed"),
            (TicketState, "OPEN", "open"),
            (TicketState, "LATE", "late"),
            (TicketState, "FLAGGED", "flagged"),
            (TriageSeverity, "CRITICAL", "critical"),
            (TriageSeverity, "HIGH", "high"),
            (TriageSeverity, "NORMAL", "normal"),
            (TriageSeverity, "LOW", "low"),
            (TriageState, "ON_TIME", "on-time"),
            (TriageState, "LATE", "late"),
        ],
    )
    def test_a_value_finds_its_member(self, enum: Type[StrEnum], name: str, value: str) -> None:
        assert enum(value) is enum[name]
        assert enum[name] == value

    @pytest.mark.parametrize(
        ("enum", "value"),
        [
            (FeatureState, "closed"),
            (ReadView, "none"),
            (TicketState, "closed"),
            (TriageSeverity, "urgent"),
            (TriageState, "on_time"),
        ],
    )
    def test_an_unknown_value_is_refused(self, enum: Type[StrEnum], value: str) -> None:
        with pytest.raises(ValueError, match="is not a valid"):
            enum(value)

    @pytest.mark.parametrize(
        "enum",
        [
            FeatureState,
            ReadView,
            TicketState,
            TriageSeverity,
            TriageState,
        ],
    )
    def test_the_values_are_unique(self, enum: Type[StrEnum]) -> None:
        values: List[str] = [member.value for member in enum]
        assert len(values) == len(set(values))

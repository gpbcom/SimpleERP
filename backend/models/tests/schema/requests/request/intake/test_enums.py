from __future__ import annotations

from enum import StrEnum
from pathlib import Path
from typing import Dict, List, Type

import pytest

from erp_models.schema.requests.request.intake import enums
from erp_models.schema.requests.request.intake.enums import GithubEventAction, GithubStateReason, IntakeRoute


class TestEnums:
    def test_the_module_is_one_file(self) -> None:
        assert Path(enums.__file__).name == "enums.py"

    @pytest.mark.parametrize("enum", [GithubEventAction, GithubStateReason, IntakeRoute])
    def test_every_enum_is_a_string_enum(self, enum: Type[StrEnum]) -> None:
        assert issubclass(enum, StrEnum)

    @pytest.mark.parametrize(
        ("enum", "expected"),
        [
            (
                GithubEventAction,
                {
                    "CLOSED": "closed",
                    "LABELED": "labeled",
                    "MILESTONED": "milestoned",
                    "OPENED": "opened",
                    "PUBLISHED": "published",
                },
            ),
            (GithubStateReason, {"COMPLETED": "completed", "NOT_PLANNED": "not-planned"}),
            (IntakeRoute, {"PUBLIC_ISSUE": "public-issue", "PRIVATE_ADVISORY": "private-advisory", "PERSON": "person"}),
        ],
    )
    def test_every_enum_has_exactly_its_members_and_values(self, enum: Type[StrEnum], expected: Dict[str, str]) -> None:
        assert {member.name: member.value for member in enum} == expected

    @pytest.mark.parametrize(
        ("enum", "name", "value"),
        [
            (GithubEventAction, "CLOSED", "closed"),
            (GithubEventAction, "PUBLISHED", "published"),
            (GithubStateReason, "COMPLETED", "completed"),
            (GithubStateReason, "NOT_PLANNED", "not-planned"),
            (IntakeRoute, "PUBLIC_ISSUE", "public-issue"),
            (IntakeRoute, "PRIVATE_ADVISORY", "private-advisory"),
            (IntakeRoute, "PERSON", "person"),
        ],
    )
    def test_a_value_finds_its_member(self, enum: Type[StrEnum], name: str, value: str) -> None:
        assert enum(value) is enum[name]
        assert enum[name] == value

    @pytest.mark.parametrize(
        ("enum", "value"),
        [(GithubEventAction, "deleted"), (GithubStateReason, "not_planned"), (IntakeRoute, "email")],
    )
    def test_an_unknown_value_is_refused(self, enum: Type[StrEnum], value: str) -> None:
        with pytest.raises(ValueError, match="is not a valid"):
            enum(value)

    @pytest.mark.parametrize("enum", [GithubEventAction, GithubStateReason, IntakeRoute])
    def test_the_values_are_unique(self, enum: Type[StrEnum]) -> None:
        values: List[str] = [member.value for member in enum]
        assert len(values) == len(set(values))

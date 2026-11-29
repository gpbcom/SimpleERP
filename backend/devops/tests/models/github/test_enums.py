from __future__ import annotations

from enum import StrEnum
from pathlib import Path
from typing import Dict, List, Type

import pytest

from erp_devops.models.github import enums
from erp_devops.models.github.enums import (
    UserFeatureLabel,
    UserLabel,
    UserTicketLabel,
)


class TestEnums:
    def test_the_module_is_one_file(self) -> None:
        assert Path(enums.__file__).name == "enums.py"

    @pytest.mark.parametrize(
        "enum",
        [
            UserFeatureLabel,
            UserLabel,
            UserTicketLabel,
        ],
    )
    def test_every_enum_is_a_string_enum(self, enum: Type[StrEnum]) -> None:
        assert issubclass(enum, StrEnum)

    @pytest.mark.parametrize(
        ("enum", "expected"),
        [
            (UserFeatureLabel, {"USER": "USER"}),
            (
                UserLabel,
                {
                    "USER": "USER",
                    "USER_FEATURE_REQUEST": "USER-FEATURE-REQUEST",
                    "USER_REPORTED_BUG": "USER-REPORTED-BUG",
                    "NEEDS_MAINTAINER_APPROVAL": "needs-maintainer-approval",
                },
            ),
            (
                UserTicketLabel,
                {"USER_FEATURE_REQUEST": "USER-FEATURE-REQUEST", "USER_REPORTED_BUG": "USER-REPORTED-BUG"},
            ),
        ],
    )
    def test_every_enum_has_exactly_its_members_and_values(self, enum: Type[StrEnum], expected: Dict[str, str]) -> None:
        assert {member.name: member.value for member in enum} == expected

    @pytest.mark.parametrize(
        ("enum", "name", "value"),
        [
            (UserFeatureLabel, "USER", "USER"),
            (UserLabel, "USER", "USER"),
            (UserLabel, "USER_FEATURE_REQUEST", "USER-FEATURE-REQUEST"),
            (UserLabel, "USER_REPORTED_BUG", "USER-REPORTED-BUG"),
            (UserLabel, "NEEDS_MAINTAINER_APPROVAL", "needs-maintainer-approval"),
            (UserTicketLabel, "USER_FEATURE_REQUEST", "USER-FEATURE-REQUEST"),
            (UserTicketLabel, "USER_REPORTED_BUG", "USER-REPORTED-BUG"),
        ],
    )
    def test_a_value_finds_its_member(self, enum: Type[StrEnum], name: str, value: str) -> None:
        assert enum(value) is enum[name]
        assert enum[name] == value

    @pytest.mark.parametrize(
        ("enum", "value"),
        [
            (UserFeatureLabel, "bug"),
            (UserLabel, "bug"),
            (UserTicketLabel, "USER"),
        ],
    )
    def test_an_unknown_value_is_refused(self, enum: Type[StrEnum], value: str) -> None:
        with pytest.raises(ValueError, match="is not a valid"):
            enum(value)

    @pytest.mark.parametrize(
        "enum",
        [
            UserFeatureLabel,
            UserLabel,
            UserTicketLabel,
        ],
    )
    def test_the_values_are_unique(self, enum: Type[StrEnum]) -> None:
        values: List[str] = [member.value for member in enum]
        assert len(values) == len(set(values))

from __future__ import annotations

from enum import StrEnum
from pathlib import Path
from typing import Dict, List, Type

import pytest

from erp_models.records.github.advisory import enums
from erp_models.records.github.advisory.enums import GithubAdvisoryState


class TestEnums:
    def test_the_module_is_one_file(self) -> None:
        assert Path(enums.__file__).name == "enums.py"

    def test_every_enum_is_a_string_enum(self) -> None:
        assert issubclass(GithubAdvisoryState, StrEnum)

    def test_every_enum_has_exactly_its_members_and_values(self) -> None:
        expected: Dict[str, str] = {"CLOSED": "closed", "PUBLISHED": "published"}
        assert {member.name: member.value for member in GithubAdvisoryState} == expected

    @pytest.mark.parametrize(("name", "value"), [("CLOSED", "closed"), ("PUBLISHED", "published")])
    def test_a_value_finds_its_member(self, name: str, value: str) -> None:
        assert GithubAdvisoryState(value) is GithubAdvisoryState[name]

    def test_an_unknown_value_is_refused(self) -> None:
        enum: Type[StrEnum] = GithubAdvisoryState
        with pytest.raises(ValueError, match="is not a valid"):
            enum("draft")

    def test_the_values_are_unique(self) -> None:
        values: List[str] = [member.value for member in GithubAdvisoryState]
        assert len(values) == len(set(values))

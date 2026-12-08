from __future__ import annotations

from enum import StrEnum
from pathlib import Path
from typing import List

import pytest

from erp_models.records.request.vote import enums
from erp_models.records.request.vote.enums import VoteState


class TestEnums:
    def test_the_module_is_one_file(self) -> None:
        assert Path(enums.__file__).name == "enums.py"

    def test_vote_state_is_a_string_enum(self) -> None:
        assert issubclass(VoteState, StrEnum)

    def test_vote_state_has_exactly_its_members_and_values(self) -> None:
        assert {member.name: member.value for member in VoteState} == {
            "COUNTED": "counted",
            "WITHDRAWN": "withdrawn",
        }

    @pytest.mark.parametrize(("name", "value"), [("COUNTED", "counted"), ("WITHDRAWN", "withdrawn")])
    def test_a_value_finds_its_member(self, name: str, value: str) -> None:
        assert VoteState(value) is VoteState[name]
        assert VoteState[name] == value

    def test_an_unknown_value_is_refused(self) -> None:
        with pytest.raises(ValueError, match="is not a valid"):
            VoteState("removed")

    def test_the_values_are_unique(self) -> None:
        values: List[str] = [member.value for member in VoteState]
        assert len(values) == len(set(values))

from __future__ import annotations

from enum import StrEnum
from pathlib import Path
from typing import List

import pytest

from erp_models.records.request.offer_choice import enums
from erp_models.records.request.offer_choice.enums import OfferChoice


class TestEnums:
    def test_the_module_is_one_file(self) -> None:
        assert Path(enums.__file__).name == "enums.py"

    def test_offer_choice_is_a_string_enum(self) -> None:
        assert issubclass(OfferChoice, StrEnum)

    def test_offer_choice_has_exactly_its_members_and_values(self) -> None:
        assert {member.name: member.value for member in OfferChoice} == {
            "ACCEPTED": "accepted",
            "DECLINED": "declined",
        }

    @pytest.mark.parametrize(("name", "value"), [("ACCEPTED", "accepted"), ("DECLINED", "declined")])
    def test_a_value_finds_its_member(self, name: str, value: str) -> None:
        assert OfferChoice(value) is OfferChoice[name]
        assert OfferChoice[name] == value

    def test_an_unknown_value_is_refused(self) -> None:
        with pytest.raises(ValueError, match="is not a valid"):
            OfferChoice("maybe")

    def test_the_values_are_unique(self) -> None:
        values: List[str] = [member.value for member in OfferChoice]
        assert len(values) == len(set(values))

from __future__ import annotations

from enum import StrEnum

import pytest

from erp_models.catalogs.assistant.tool.enums import ToolEffect


class TestEnums:
    def test_the_enum_is_a_string_enum(self) -> None:
        assert issubclass(ToolEffect, StrEnum)

    def test_the_members_and_their_values(self) -> None:
        assert {member.name: member.value for member in ToolEffect} == {
            "IRREVERSIBLE": "irreversible",
            "READ": "read",
            "WRITE": "write",
        }

    def test_the_values_are_unique(self) -> None:
        values = [member.value for member in ToolEffect]

        assert len(values) == len(set(values))

    @pytest.mark.parametrize("value", ["irreversible", "read", "write"])
    def test_a_member_is_found_by_its_value(self, value: str) -> None:
        assert ToolEffect(value).value == value

    def test_an_unknown_value_is_refused(self) -> None:
        with pytest.raises(ValueError, match="delete"):
            ToolEffect("delete")

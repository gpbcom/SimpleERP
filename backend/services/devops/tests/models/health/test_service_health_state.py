from __future__ import annotations

from enum import StrEnum

import pytest

from erp_devops.models.health.enums import ServiceHealthState


class TestServiceHealthState:
    def test_it_is_a_string_enum(self) -> None:
        assert issubclass(ServiceHealthState, StrEnum)

    def test_the_members_are_exactly_these(self) -> None:
        assert [member.name for member in ServiceHealthState] == ["OK"]

    @pytest.mark.parametrize(("member", "text"), [(ServiceHealthState.OK, "ok")])
    def test_each_member_has_its_text_value(self, member: ServiceHealthState, text: str) -> None:
        assert member.value == text
        assert member == text
        assert ServiceHealthState(text) is member

    def test_an_unknown_text_is_not_a_member(self) -> None:
        with pytest.raises(ValueError, match="down"):
            ServiceHealthState("down")

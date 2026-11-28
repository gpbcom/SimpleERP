from __future__ import annotations

from enum import StrEnum

import pytest

from erp_devops.models.github.enums import UserTicketLabel


class TestUserTicketLabel:
    def test_the_members_and_their_values(self) -> None:
        assert {member.name: member.value for member in UserTicketLabel} == {
            "USER_FEATURE_REQUEST": "USER-FEATURE-REQUEST",
            "USER_REPORTED_BUG": "USER-REPORTED-BUG",
        }

    def test_it_is_a_string_enum(self) -> None:
        assert issubclass(UserTicketLabel, StrEnum)

    @pytest.mark.parametrize("value", ["USER-FEATURE-REQUEST", "USER-REPORTED-BUG"])
    def test_a_value_finds_its_member(self, value: str) -> None:
        assert UserTicketLabel(value).value == value

    def test_an_unknown_value_is_refused(self) -> None:
        with pytest.raises(ValueError, match="is not a valid UserTicketLabel"):
            UserTicketLabel("USER")

from __future__ import annotations

from enum import StrEnum

import pytest

from erp_devops.models.github.enums import UserLabel


class TestUserLabel:
    def test_the_members_and_their_values(self) -> None:
        assert {member.name: member.value for member in UserLabel} == {
            "USER": "USER",
            "USER_FEATURE_REQUEST": "USER-FEATURE-REQUEST",
            "USER_REPORTED_BUG": "USER-REPORTED-BUG",
            "NEEDS_MAINTAINER_APPROVAL": "needs-maintainer-approval",
        }

    def test_it_is_a_string_enum(self) -> None:
        assert issubclass(UserLabel, StrEnum)

    @pytest.mark.parametrize(
        "value", ["USER", "USER-FEATURE-REQUEST", "USER-REPORTED-BUG", "needs-maintainer-approval"]
    )
    def test_a_value_finds_its_member(self, value: str) -> None:
        assert UserLabel(value).value == value

    def test_an_unknown_value_is_refused(self) -> None:
        with pytest.raises(ValueError, match="not a valid UserLabel"):
            UserLabel("bug")

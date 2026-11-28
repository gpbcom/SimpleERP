from __future__ import annotations

from enum import StrEnum

from erp_devops.models.github.enums import UserFeatureLabel


class TestUserFeatureLabel:
    def test_the_members_and_their_values(self) -> None:
        assert {member.name: member.value for member in UserFeatureLabel} == {"USER": "USER"}

    def test_it_is_a_string_enum(self) -> None:
        assert issubclass(UserFeatureLabel, StrEnum)
        assert UserFeatureLabel.USER == "USER"

    def test_a_value_finds_its_member(self) -> None:
        assert UserFeatureLabel("USER") is UserFeatureLabel.USER

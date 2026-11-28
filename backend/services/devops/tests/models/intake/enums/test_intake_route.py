from __future__ import annotations

from enum import StrEnum

import pytest

from erp_devops.models.intake.enums import IntakeRoute


class TestIntakeRoute:
    def test_it_is_a_string_enum(self) -> None:
        assert issubclass(IntakeRoute, StrEnum)

    def test_it_has_exactly_the_three_routes(self) -> None:
        assert [member.name for member in IntakeRoute] == ["PUBLIC_ISSUE", "PRIVATE_ADVISORY", "PERSON"]

    @pytest.mark.parametrize(
        ("member", "value"),
        [
            (IntakeRoute.PUBLIC_ISSUE, "public_issue"),
            (IntakeRoute.PRIVATE_ADVISORY, "private_advisory"),
            (IntakeRoute.PERSON, "person"),
        ],
    )
    def test_each_member_has_its_value(self, member: IntakeRoute, value: str) -> None:
        assert member.value == value
        assert IntakeRoute(value) is member

    def test_an_unknown_value_is_refused(self) -> None:
        with pytest.raises(ValueError, match="email"):
            IntakeRoute("email")

from __future__ import annotations

from enum import StrEnum

import pytest

from erp_devops.models.requests.enums import RequestKind


class TestRequestKind:
    def test_it_is_a_string_enum(self) -> None:
        assert issubclass(RequestKind, StrEnum)

    def test_it_has_exactly_its_members_and_values(self) -> None:
        assert {member.name: member.value for member in RequestKind} == {"BUG": "bug", "FEATURE": "feature"}

    @pytest.mark.parametrize("value", ["bug", "feature"])
    def test_a_value_finds_its_member(self, value: str) -> None:
        assert RequestKind(value).value == value

    def test_an_unknown_value_is_refused(self) -> None:
        with pytest.raises(ValueError, match="is not a valid"):
            RequestKind("question")

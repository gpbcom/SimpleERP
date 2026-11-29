from __future__ import annotations

from enum import StrEnum
from pathlib import Path

import pytest

from erp_testing.models.stand_in import enums
from erp_testing.models.stand_in.enums import HttpMethod


class TestEnums:
    @pytest.mark.parametrize(
        ("name", "value"),
        [
            ("GET", "GET"),
            ("POST", "POST"),
            ("PUT", "PUT"),
            ("PATCH", "PATCH"),
            ("DELETE", "DELETE"),
        ],
    )
    def test_each_http_method_has_its_value(self, name: str, value: str) -> None:
        assert HttpMethod[name].value == value

    def test_http_method_has_exactly_the_five_members(self) -> None:
        assert [member.name for member in HttpMethod] == ["GET", "POST", "PUT", "PATCH", "DELETE"]

    def test_http_method_is_a_string_enum(self) -> None:
        assert issubclass(HttpMethod, StrEnum)

    def test_http_method_values_are_unique(self) -> None:
        values = [member.value for member in HttpMethod]
        assert len(values) == len(set(values))

    def test_the_stand_in_enums_live_in_an_enums_file(self) -> None:
        assert Path(str(enums.__file__)).name == "enums.py"

from __future__ import annotations

from enum import StrEnum

from common_storage_lib.tables.base.enums import ValueKind


class TestEnums:
    """Tests of the enums of ``common_storage_lib.tables.base``."""

    def test_value_kind_is_a_string_enum(self) -> None:
        """Check that ``ValueKind`` is a ``StrEnum``."""
        assert issubclass(ValueKind, StrEnum)

    def test_value_kind_has_exactly_the_seven_kinds(self) -> None:
        """Check that ``ValueKind`` holds the seven kinds, in kebab case."""
        values = {member.name: member.value for member in ValueKind}
        assert values == {
            "BOOLEAN": "boolean",
            "DATE": "date",
            "EMPTY_LIST": "empty-list",
            "EMPTY_OBJECT": "empty-object",
            "NULL": "null",
            "NUMBER": "number",
            "TEXT": "text",
        }

    def test_value_kind_members_are_sorted_by_name(self) -> None:
        """Check that the members of ``ValueKind`` are declared sorted by name."""
        names = [member.name for member in ValueKind]
        assert names == sorted(names)

    def test_value_kind_values_are_unique(self) -> None:
        """Check that no two members of ``ValueKind`` share a value."""
        values = [member.value for member in ValueKind]
        assert len(values) == len(set(values))

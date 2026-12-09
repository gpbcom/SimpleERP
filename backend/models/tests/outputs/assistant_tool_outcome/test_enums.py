from __future__ import annotations

from enum import StrEnum
from pathlib import Path
from typing import Dict

from erp_models.outputs.assistant_tool_outcome import enums
from erp_models.outputs.assistant_tool_outcome.enums import ToolOutcomeStatus


class TestEnums:
    def test_the_enums_are_in_a_file_named_enums_py(self) -> None:
        assert Path(enums.__file__).name == "enums.py"

    def test_it_is_a_string_enum(self) -> None:
        assert issubclass(ToolOutcomeStatus, StrEnum)

    def test_its_members_and_values_are_exactly_the_specified_ones(self) -> None:
        expected: Dict[str, str] = {
            "CONFIRMATION_NEEDED": "confirmation-needed",
            "FAILED": "failed",
            "INVALID": "invalid",
            "REFUSED": "refused",
            "SERVED": "served",
        }
        assert {member.name: member.value for member in ToolOutcomeStatus} == expected

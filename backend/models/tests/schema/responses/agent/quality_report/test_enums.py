from __future__ import annotations

from enum import StrEnum
from pathlib import Path
from typing import Dict, List

import pytest

from erp_models.schema.responses.agent.quality_report import enums
from erp_models.schema.responses.agent.quality_report.enums import KpiName


class TestEnums:
    EXPECTED: Dict[str, str] = {
        "APPROVAL_RATE": "approval-rate",
        "TIME_TO_TRIAGE": "time-to-triage",
        "TIME_TO_SHIP": "time-to-ship",
        "REPAIR_CYCLES": "repair-cycles",
        "FIRST_PASS_VERIFICATION": "first-pass-verification",
        "SPEC_CHECK_PASS_RATE": "spec-check-pass-rate",
        "REWORK": "rework",
    }

    def test_the_module_is_one_file(self) -> None:
        assert Path(enums.__file__).name == "enums.py"

    def test_the_kpi_name_is_a_string_enum(self) -> None:
        assert issubclass(KpiName, StrEnum)

    def test_the_kpi_name_has_exactly_its_members_and_values(self) -> None:
        assert {member.name: member.value for member in KpiName} == self.EXPECTED

    @pytest.mark.parametrize(("name", "value"), list(EXPECTED.items()))
    def test_a_value_finds_its_member(self, name: str, value: str) -> None:
        assert KpiName(value) is KpiName[name]
        assert KpiName[name] == value

    @pytest.mark.parametrize("value", ["approval", "Rework", "", "cost"])
    def test_an_unknown_value_is_refused(self, value: str) -> None:
        with pytest.raises(ValueError, match="is not a valid"):
            KpiName(value)

    def test_the_values_are_unique(self) -> None:
        values: List[str] = [member.value for member in KpiName]
        assert len(values) == len(set(values))

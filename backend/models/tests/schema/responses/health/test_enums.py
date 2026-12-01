from __future__ import annotations

from enum import StrEnum
from pathlib import Path

from erp_models.schema.responses.health import enums
from erp_models.schema.responses.health.enums import HealthState


class TestEnums:
    def test_the_enums_are_in_a_file_named_enums_py(self) -> None:
        assert Path(enums.__file__).name == "enums.py"

    def test_it_is_a_string_enum(self) -> None:
        assert issubclass(HealthState, StrEnum)

    def test_ok_is_the_string_ok(self) -> None:
        assert HealthState.OK == "ok"
        assert HealthState.OK.value == "ok"

    def test_its_values_are_unique(self) -> None:
        values = [member.value for member in HealthState]
        assert len(values) == len(set(values))
        assert len(HealthState.__members__) == len(values)
        assert HealthState("ok") is HealthState.OK

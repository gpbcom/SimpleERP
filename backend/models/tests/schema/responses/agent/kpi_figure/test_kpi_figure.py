from __future__ import annotations

from typing import Dict

import pytest
from pydantic import BaseModel, JsonValue, ValidationError

from erp_models.schema.responses.agent.kpi_figure.kpi_figure import KpiFigure
from erp_models.schema.responses.agent.quality_report.enums import KpiName


class TestKpiFigure:
    def minimal_fields(self) -> Dict[str, JsonValue]:
        return {"name": "approval-rate", "unit": "percent"}

    def valid_fields(self) -> Dict[str, JsonValue]:
        return {"name": "time-to-ship", "value": 36.5, "unit": "hours", "sample_size": 12, "enough": True}

    def test_a_kpi_figure_is_a_pydantic_model(self) -> None:
        assert issubclass(KpiFigure, BaseModel)

    def test_defaults(self) -> None:
        built = KpiFigure.model_validate(self.minimal_fields())
        assert built.name is KpiName.APPROVAL_RATE
        assert built.value is None
        assert built.sample_size == 0
        assert built.enough is False

    def test_full_valid_construction(self) -> None:
        built = KpiFigure.model_validate(self.valid_fields())
        assert built.name is KpiName.TIME_TO_SHIP
        assert built.value == 36.5
        assert built.unit == "hours"
        assert built.sample_size == 12
        assert built.enough is True

    def test_the_example_of_the_use_case_holds_71_percent_as_a_share_of_71(self) -> None:
        built = KpiFigure.model_validate(
            {"name": "approval-rate", "value": 71, "unit": "percent", "sample_size": 100, "enough": True}
        )
        assert built.value == 71
        assert built.unit == "percent"

    @pytest.mark.parametrize("unit", ["percent", "hours", "cycles_per_ticket"])
    def test_every_unit_is_accepted(self, unit: str) -> None:
        values = self.valid_fields()
        values["unit"] = unit
        assert KpiFigure.model_validate(values).unit == unit

    @pytest.mark.parametrize(("name", "default"), [("value", None), ("sample_size", 0), ("enough", False)])
    def test_none_becomes_the_default(self, name: str, default: JsonValue) -> None:
        values = self.valid_fields()
        values[name] = None
        assert getattr(KpiFigure.model_validate(values), name) == default

    @pytest.mark.parametrize(
        ("name", "value"),
        [
            ("name", "cost"),
            ("name", None),
            ("name", 3),
            ("unit", "days"),
            ("unit", None),
            ("unit", 3),
            ("value", "high"),
            ("value", True),
            ("sample_size", -1),
            ("sample_size", True),
            ("sample_size", "5"),
            ("enough", "yes"),
        ],
    )
    def test_rejects_bad_values(self, name: str, value: JsonValue) -> None:
        values = self.valid_fields()
        values[name] = value
        with pytest.raises(Exception):  # noqa: B017, PT011
            KpiFigure.model_validate(values)

    def test_rejects_unknown_keys(self) -> None:
        values = self.valid_fields()
        values["extra"] = "x"
        with pytest.raises(ValidationError):
            KpiFigure.model_validate(values)

    def test_the_figure_is_frozen(self) -> None:
        built = KpiFigure.model_validate(self.valid_fields())
        with pytest.raises(ValidationError):
            built.value = 1.0

    def test_round_trip(self) -> None:
        built = KpiFigure.model_validate(self.valid_fields())
        assert KpiFigure.model_validate(built.model_dump()) == built
        assert KpiFigure.model_validate(built.model_dump(mode="json")) == built
        assert KpiFigure.model_validate_json(built.model_dump_json()) == built

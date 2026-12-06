from __future__ import annotations

from typing import Dict

import pytest
from pydantic import BaseModel, JsonValue, ValidationError

from erp_models.schema.responses.agent.kind_quality.kind_quality import KindQuality
from erp_models.schema.responses.agent.kpi_figure.kpi_figure import KpiFigure


class TestKindQuality:
    FIGURE: Dict[str, JsonValue] = {
        "name": "approval-rate",
        "value": 71,
        "unit": "percent",
        "sample_size": 100,
        "enough": True,
    }

    def minimal_fields(self) -> Dict[str, JsonValue]:
        return {"kind": "bug"}

    def valid_fields(self) -> Dict[str, JsonValue]:
        return {"kind": "feature", "run_count": 100, "figures": [self.FIGURE], "message": "Not enough runs"}

    def test_a_kind_quality_is_a_pydantic_model(self) -> None:
        assert issubclass(KindQuality, BaseModel)

    def test_defaults(self) -> None:
        built = KindQuality.model_validate(self.minimal_fields())
        assert built.kind == "bug"
        assert built.run_count == 0
        assert built.figures == []
        assert built.message is None

    def test_full_valid_construction(self) -> None:
        built = KindQuality.model_validate(self.valid_fields())
        assert built.kind == "feature"
        assert built.run_count == 100
        assert built.message == "Not enough runs"
        assert len(built.figures) == 1
        assert isinstance(built.figures[0], KpiFigure)
        assert built.figures[0].value == 71

    @pytest.mark.parametrize(("name", "default"), [("run_count", 0), ("figures", []), ("message", None)])
    def test_none_becomes_the_default(self, name: str, default: JsonValue) -> None:
        values = self.valid_fields()
        values[name] = None
        assert getattr(KindQuality.model_validate(values), name) == default

    @pytest.mark.parametrize(
        ("name", "value"),
        [
            ("kind", ""),
            ("kind", "   "),
            ("kind", None),
            ("kind", 5),
            ("run_count", -1),
            ("run_count", True),
            ("run_count", "5"),
            ("message", 5),
            ("figures", "none"),
            ("figures", [{"name": "cost", "unit": "percent"}]),
            ("figures", [5]),
        ],
    )
    def test_rejects_bad_values(self, name: str, value: JsonValue) -> None:
        values = self.valid_fields()
        values[name] = value
        with pytest.raises(Exception):  # noqa: B017, PT011
            KindQuality.model_validate(values)

    def test_rejects_unknown_keys(self) -> None:
        values = self.valid_fields()
        values["extra"] = "x"
        with pytest.raises(ValidationError):
            KindQuality.model_validate(values)

    def test_round_trip(self) -> None:
        built = KindQuality.model_validate(self.valid_fields())
        assert KindQuality.model_validate(built.model_dump()) == built
        assert KindQuality.model_validate(built.model_dump(mode="json")) == built
        assert KindQuality.model_validate_json(built.model_dump_json()) == built

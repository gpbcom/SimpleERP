from __future__ import annotations

from datetime import UTC, datetime
from typing import Dict

import pytest
from pydantic import BaseModel, JsonValue, ValidationError

from erp_models.schema.responses.agent.quality.exceptions import (
    SEQualitySummaryInvalidEnough,
    SEQualitySummaryInvalidFigures,
    SEQualitySummaryInvalidKinds,
    SEQualitySummaryInvalidMessage,
    SEQualitySummaryInvalidPeriodFrom,
    SEQualitySummaryInvalidPeriodTo,
)
from erp_models.schema.responses.agent.quality.report import QualityReport
from erp_models.schema.responses.agent.quality.summary import QualitySummary


class TestQualitySummary:
    FIGURE: Dict[str, JsonValue] = {
        "name": "approval-rate",
        "value": 71,
        "unit": "percent",
        "sample_size": 100,
        "enough": True,
    }

    def minimal_fields(self) -> Dict[str, JsonValue]:
        return {"from": "2026-11-01T00:00:00+00:00", "to": "2026-12-01T00:00:00+00:00"}

    def valid_fields(self) -> Dict[str, JsonValue]:
        return {
            "from": "2026-11-01T00:00:00+00:00",
            "to": "2026-12-01T00:00:00+00:00",
            "figures": [self.FIGURE],
            "kinds": [{"kind": "bug", "run_count": 100, "figures": [self.FIGURE]}],
            "enough": True,
            "message": "Enough runs",
        }

    def test_a_quality_summary_is_a_pydantic_model(self) -> None:
        assert issubclass(QualitySummary, BaseModel)

    def test_defaults(self) -> None:
        built = QualitySummary.model_validate(self.minimal_fields())
        assert built.figures == []
        assert built.kinds == []
        assert built.enough is False
        assert built.message is None

    def test_full_valid_construction(self) -> None:
        built = QualitySummary.model_validate(self.valid_fields())
        assert built.period_from == datetime(2026, 11, 1, tzinfo=UTC)
        assert built.period_to == datetime(2026, 12, 1, tzinfo=UTC)
        assert built.figures[0].value == 71
        assert built.kinds[0].kind == "bug"
        assert built.enough is True
        assert built.message == "Enough runs"

    def test_none_becomes_the_default(self) -> None:
        values = self.valid_fields()
        values["message"] = None
        values["figures"] = None
        values["kinds"] = None
        values["enough"] = None
        built = QualitySummary.model_validate(values)
        assert (built.message, built.figures, built.kinds, built.enough) == (None, [], [], False)

    @pytest.mark.parametrize(
        ("name", "value", "error"),
        [
            ("from", "yesterday", SEQualitySummaryInvalidPeriodFrom),
            ("from", None, SEQualitySummaryInvalidPeriodFrom),
            ("from", 5, SEQualitySummaryInvalidPeriodFrom),
            ("to", "tomorrow", SEQualitySummaryInvalidPeriodTo),
            ("to", None, SEQualitySummaryInvalidPeriodTo),
            ("figures", "none", SEQualitySummaryInvalidFigures),
            ("figures", [5], SEQualitySummaryInvalidFigures),
            ("kinds", "none", SEQualitySummaryInvalidKinds),
            ("kinds", [5], SEQualitySummaryInvalidKinds),
            ("enough", "yes", SEQualitySummaryInvalidEnough),
            ("enough", 1, SEQualitySummaryInvalidEnough),
            ("message", 5, SEQualitySummaryInvalidMessage),
            ("message", "  ", SEQualitySummaryInvalidMessage),
        ],
    )
    def test_rejects_bad_values(self, name: str, value: JsonValue, error: type) -> None:
        values = self.valid_fields()
        values[name] = value
        with pytest.raises(error):
            QualitySummary.model_validate(values)

    def test_rejects_unknown_keys(self) -> None:
        values = self.valid_fields()
        values["extra"] = "x"
        with pytest.raises(ValidationError):
            QualitySummary.model_validate(values)

    def test_round_trip(self) -> None:
        built = QualitySummary.model_validate(self.valid_fields())
        assert QualitySummary.model_validate(built.model_dump()) == built
        assert QualitySummary.model_validate(built.model_dump(mode="json")) == built
        assert QualitySummary.model_validate_json(built.model_dump_json()) == built

    @pytest.mark.parametrize("mode", ["python", "json"])
    def test_the_dump_keeps_the_keys_from_and_to(self, mode: str) -> None:
        built = QualitySummary.model_validate(self.valid_fields())
        assert list(built.model_dump(mode=mode)) == ["from", "to", "figures", "kinds", "enough", "message"]

    def test_it_validates_from_the_alias_keys_and_the_field_names(self) -> None:
        by_alias = QualitySummary.model_validate(self.minimal_fields())
        by_name = QualitySummary.model_validate(
            {"period_from": "2026-11-01T00:00:00+00:00", "period_to": "2026-12-01T00:00:00+00:00"}
        )
        assert by_alias == by_name

    def test_from_report_copies_the_fields_of_a_quality_report(self) -> None:
        report = QualityReport.model_validate(
            {
                "period_from": "2026-11-01T00:00:00+00:00",
                "period_to": "2026-12-01T00:00:00+00:00",
                "overall": [self.FIGURE],
                "per_kind": [{"kind": "bug", "run_count": 100, "figures": [self.FIGURE]}],
                "enough": True,
            }
        )
        built = QualitySummary.from_report(report)
        assert built.period_from == report.period_from
        assert built.period_to == report.period_to
        assert built.figures == report.overall
        assert built.kinds == report.per_kind
        assert built.enough is True
        assert built.message is None

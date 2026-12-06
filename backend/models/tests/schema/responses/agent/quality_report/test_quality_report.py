from __future__ import annotations

from datetime import UTC, datetime
from typing import Dict

import pytest
from pydantic import BaseModel, JsonValue, ValidationError

from erp_models.schema.responses.agent.quality_report.quality_report import QualityReport


class TestQualityReport:
    FIGURE: Dict[str, JsonValue] = {
        "name": "approval-rate",
        "value": 71,
        "unit": "percent",
        "sample_size": 100,
        "enough": True,
    }

    def minimal_fields(self) -> Dict[str, JsonValue]:
        return {
            "period_from": "2026-11-01T00:00:00+00:00",
            "period_to": "2026-12-01T00:00:00+00:00",
            "message": "Not enough runs",
        }

    def valid_fields(self) -> Dict[str, JsonValue]:
        return {
            "period_from": "2026-11-01T00:00:00+00:00",
            "period_to": "2026-12-01T00:00:00+00:00",
            "overall": [self.FIGURE],
            "per_kind": [{"kind": "bug", "run_count": 100, "figures": [self.FIGURE]}],
            "enough": True,
        }

    def not_enough_fields(self) -> Dict[str, JsonValue]:
        values = self.valid_fields()
        values["enough"] = False
        values["message"] = "Not enough runs"
        return values

    def test_a_quality_report_is_a_pydantic_model(self) -> None:
        assert issubclass(QualityReport, BaseModel)

    def test_defaults(self) -> None:
        built = QualityReport.model_validate(self.minimal_fields())
        assert built.overall == []
        assert built.per_kind == []
        assert built.enough is False
        assert built.message == "Not enough runs"

    def test_full_valid_construction(self) -> None:
        built = QualityReport.model_validate(self.valid_fields())
        assert built.period_from == datetime(2026, 11, 1, tzinfo=UTC)
        assert built.period_to == datetime(2026, 12, 1, tzinfo=UTC)
        assert built.overall[0].value == 71
        assert built.per_kind[0].kind == "bug"
        assert built.enough is True
        assert built.message is None

    def test_none_becomes_the_default(self) -> None:
        values = self.valid_fields()
        values["message"] = None
        values["overall"] = None
        values["per_kind"] = None
        built = QualityReport.model_validate(values)
        assert (built.message, built.overall, built.per_kind) == (None, [], [])

    def test_not_enough_runs_carries_its_message(self) -> None:
        built = QualityReport.model_validate(self.not_enough_fields())
        assert built.enough is False
        assert built.message == "Not enough runs"

    @pytest.mark.parametrize("message", [None, "", "Too few", "not enough runs"])
    def test_a_report_without_enough_runs_needs_the_exact_message(self, message: JsonValue) -> None:
        values = self.not_enough_fields()
        values["message"] = message
        with pytest.raises(Exception):  # noqa: B017, PT011
            QualityReport.model_validate(values)

    def test_a_period_ending_before_it_starts_is_refused(self) -> None:
        values = self.valid_fields()
        values["period_to"] = "2026-10-01T00:00:00+00:00"
        with pytest.raises(Exception):  # noqa: B017, PT011
            QualityReport.model_validate(values)

    @pytest.mark.parametrize(
        ("name", "value"),
        [
            ("period_from", "yesterday"),
            ("period_from", "2026-11-01T00:00:00"),
            ("period_from", None),
            ("period_to", "tomorrow"),
            ("period_to", None),
            ("overall", "none"),
            ("overall", [5]),
            ("per_kind", [5]),
            ("enough", "yes"),
        ],
    )
    def test_rejects_bad_values(self, name: str, value: JsonValue) -> None:
        values = self.valid_fields()
        values[name] = value
        with pytest.raises(Exception):  # noqa: B017, PT011
            QualityReport.model_validate(values)

    def test_rejects_unknown_keys(self) -> None:
        values = self.valid_fields()
        values["extra"] = "x"
        with pytest.raises(ValidationError):
            QualityReport.model_validate(values)

    def test_round_trip(self) -> None:
        built = QualityReport.model_validate(self.valid_fields())
        assert QualityReport.model_validate(built.model_dump()) == built
        assert QualityReport.model_validate(built.model_dump(mode="json")) == built
        assert QualityReport.model_validate_json(built.model_dump_json()) == built

from __future__ import annotations

from importlib import import_module
from typing import Dict, Type

import pytest
from pydantic import BaseModel, JsonValue, ValidationError


class TestTriageSummary:
    def model(self) -> Type[BaseModel]:
        model: Type[BaseModel] = import_module(
            "erp_models.schema.responses.request.triage_summary.triage_summary"
        ).TriageSummary
        return model

    def error(self, name: str) -> Type[Exception]:
        error: Type[Exception] = getattr(
            import_module("erp_models.schema.responses.request.triage_summary.exceptions"), name
        )
        return error

    def valid_fields(self) -> Dict[str, JsonValue]:
        return {"severity": "high", "priority": 2, "state": "late"}

    def test_full_valid_construction(self) -> None:
        values = self.valid_fields()
        built = self.model().model_validate(values)
        assert built.model_dump(mode="json") == values

    def test_defaults(self) -> None:
        required: Dict[str, JsonValue] = {}
        defaults: Dict[str, JsonValue] = {"severity": "normal", "priority": 1, "state": "on-time"}
        built = self.model().model_validate(required)
        assert built.model_dump(mode="json") == {**required, **defaults}

    @pytest.mark.parametrize("name", ["severity", "priority", "state"])
    def test_none_becomes_the_default(self, name: str) -> None:
        values = self.valid_fields()
        defaults: Dict[str, JsonValue] = {"severity": "normal", "priority": 1, "state": "on-time"}
        values[name] = None
        built = self.model().model_validate(values)
        assert built.model_dump(mode="json")[name] == defaults[name]

    @pytest.mark.parametrize(
        ("name", "value", "error"),
        [
            ("severity", "urgent", "SETriageSummaryInvalidSeverity"),
            ("severity", "", "SETriageSummaryInvalidSeverity"),
            ("severity", 3, "SETriageSummaryInvalidSeverity"),
            ("severity", True, "SETriageSummaryInvalidSeverity"),
            ("priority", 0, "SETriageSummaryInvalidPriority"),
            ("priority", -1, "SETriageSummaryInvalidPriority"),
            ("priority", True, "SETriageSummaryInvalidPriority"),
            ("priority", "2", "SETriageSummaryInvalidPriority"),
            ("priority", 1.5, "SETriageSummaryInvalidPriority"),
            ("state", "early", "SETriageSummaryInvalidState"),
            ("state", "", "SETriageSummaryInvalidState"),
            ("state", 3, "SETriageSummaryInvalidState"),
            ("state", True, "SETriageSummaryInvalidState"),
        ],
    )
    def test_rejects_bad_values(self, name: str, value: JsonValue, error: str) -> None:
        values = self.valid_fields()
        values[name] = value
        with pytest.raises(self.error(error)):
            self.model().model_validate(values)

    @pytest.mark.parametrize(
        "error", ["SETriageSummaryInvalidSeverity", "SETriageSummaryInvalidPriority", "SETriageSummaryInvalidState"]
    )
    def test_every_field_error_shares_the_base_exception(self, error: str) -> None:
        assert issubclass(self.error(error), self.error("SEInvalidTriageSummaryException"))

    def test_rejects_unknown_keys(self) -> None:
        values = self.valid_fields()
        values["extra"] = "x"
        with pytest.raises(ValidationError):
            self.model().model_validate(values)

    def test_round_trip(self) -> None:
        built = self.model().model_validate(self.valid_fields())
        assert self.model().model_validate(built.model_dump()) == built
        assert self.model().model_validate_json(built.model_dump_json()) == built

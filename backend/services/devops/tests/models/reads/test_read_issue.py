from __future__ import annotations

from importlib import import_module
from typing import Dict, Type

import pytest
from pydantic import BaseModel, JsonValue, ValidationError


class TestReadIssue:
    def model(self) -> Type[BaseModel]:
        model: Type[BaseModel] = import_module("erp_devops.models.reads.read_issue").ReadIssue
        return model

    def error(self, name: str) -> Type[Exception]:
        error: Type[Exception] = getattr(import_module("erp_devops.models.reads.exceptions"), name)
        return error

    def valid_fields(self) -> Dict[str, JsonValue]:
        return {"number": 7, "labels": ["USER", "late"], "updated_at": "2026-11-28T10:00:00Z"}

    def test_full_valid_construction(self) -> None:
        values = self.valid_fields()
        built = self.model().model_validate(values)
        assert built.model_dump(mode="json") == values

    def test_defaults(self) -> None:
        required: Dict[str, JsonValue] = {"number": 7, "updated_at": "2026-11-28T10:00:00Z"}
        defaults: Dict[str, JsonValue] = {"labels": []}
        built = self.model().model_validate(required)
        assert built.model_dump(mode="json") == {**required, **defaults}

    @pytest.mark.parametrize("name", ["labels"])
    def test_none_becomes_the_default(self, name: str) -> None:
        values = self.valid_fields()
        defaults: Dict[str, JsonValue] = {"labels": []}
        values[name] = None
        built = self.model().model_validate(values)
        assert built.model_dump(mode="json")[name] == defaults[name]

    @pytest.mark.parametrize(
        ("name", "error"),
        [("number", "SEReadIssueInvalidNumber"), ("updated_at", "SEReadIssueInvalidUpdatedAt")],
    )
    def test_none_is_refused_where_there_is_no_default(self, name: str, error: str) -> None:
        values = self.valid_fields()
        values[name] = None
        with pytest.raises(self.error(error)):
            self.model().model_validate(values)

    @pytest.mark.parametrize("name", ["number", "updated_at"])
    def test_a_missing_required_field_is_refused(self, name: str) -> None:
        values = self.valid_fields()
        del values[name]
        with pytest.raises((ValidationError, self.error("SEInvalidReadIssueException"))):
            self.model().model_validate(values)

    @pytest.mark.parametrize(
        ("name", "value", "error"),
        [
            ("number", 0, "SEReadIssueInvalidNumber"),
            ("number", -1, "SEReadIssueInvalidNumber"),
            ("number", True, "SEReadIssueInvalidNumber"),
            ("number", "7", "SEReadIssueInvalidNumber"),
            ("number", 1.5, "SEReadIssueInvalidNumber"),
            ("labels", "USER", "SEReadIssueInvalidLabels"),
            ("labels", 3, "SEReadIssueInvalidLabels"),
            ("labels", [1], "SEReadIssueInvalidLabels"),
            ("labels", [True], "SEReadIssueInvalidLabels"),
            ("labels", [""], "SEReadIssueInvalidLabels"),
            ("updated_at", "", "SEReadIssueInvalidUpdatedAt"),
            ("updated_at", "   ", "SEReadIssueInvalidUpdatedAt"),
            ("updated_at", 3, "SEReadIssueInvalidUpdatedAt"),
            ("updated_at", True, "SEReadIssueInvalidUpdatedAt"),
        ],
    )
    def test_rejects_bad_values(self, name: str, value: JsonValue, error: str) -> None:
        values = self.valid_fields()
        values[name] = value
        with pytest.raises(self.error(error)):
            self.model().model_validate(values)

    @pytest.mark.parametrize(
        "error", ["SEReadIssueInvalidNumber", "SEReadIssueInvalidLabels", "SEReadIssueInvalidUpdatedAt"]
    )
    def test_every_field_error_shares_the_base_exception(self, error: str) -> None:
        assert issubclass(self.error(error), self.error("SEInvalidReadIssueException"))

    def test_rejects_unknown_keys(self) -> None:
        values = self.valid_fields()
        values["extra"] = "x"
        with pytest.raises(ValidationError):
            self.model().model_validate(values)

    def test_round_trip(self) -> None:
        built = self.model().model_validate(self.valid_fields())
        assert self.model().model_validate(built.model_dump()) == built
        assert self.model().model_validate_json(built.model_dump_json()) == built

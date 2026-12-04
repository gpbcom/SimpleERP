from __future__ import annotations

from importlib import import_module
from typing import Dict, Type

import pytest
from pydantic import BaseModel, JsonValue, ValidationError


class TestRequestItem:
    def model(self) -> Type[BaseModel]:
        model: Type[BaseModel] = import_module("erp_models.schema.responses.request_item.request_item").RequestItem
        return model

    def error(self, name: str) -> Type[Exception]:
        error: Type[Exception] = getattr(import_module("erp_models.schema.responses.request_item.exceptions"), name)
        return error

    def valid_fields(self) -> Dict[str, JsonValue]:
        return {
            "reference": "sub-0001",
            "company": "Acme",
            "reporter": "Ada",
            "kind": "bug",
            "text": "The total is wrong.",
            "status": "received",
            "state": "Active",
            "private": False,
            "issue": 5,
            "examples": ["70 % insurer, 30 % tenant."],
            "case_state": None,
        }

    def test_full_valid_construction(self) -> None:
        values = self.valid_fields()
        built = self.model().model_validate(values)
        assert built.model_dump(mode="json") == values

    def test_defaults(self) -> None:
        required: Dict[str, JsonValue] = {
            "reference": "sub-0001",
            "company": "Acme",
            "reporter": "Ada",
            "kind": "bug",
            "status": "received",
        }
        defaults: Dict[str, JsonValue] = {
            "text": None,
            "state": "Active",
            "private": False,
            "issue": None,
            "examples": [],
            "case_state": None,
        }
        built = self.model().model_validate(required)
        assert built.model_dump(mode="json") == {**required, **defaults}

    @pytest.mark.parametrize("name", ["text", "state", "private", "issue", "examples", "case_state"])
    def test_none_becomes_the_default(self, name: str) -> None:
        values = self.valid_fields()
        defaults: Dict[str, JsonValue] = {
            "text": None,
            "state": "Active",
            "private": False,
            "issue": None,
            "examples": [],
            "case_state": None,
        }
        values[name] = None
        built = self.model().model_validate(values)
        assert built.model_dump(mode="json")[name] == defaults[name]

    @pytest.mark.parametrize(
        ("name", "error"),
        [
            ("reference", "SERequestItemInvalidReference"),
            ("company", "SERequestItemInvalidCompany"),
            ("reporter", "SERequestItemInvalidReporter"),
            ("kind", "SERequestItemInvalidKind"),
            ("status", "SERequestItemInvalidStatus"),
        ],
    )
    def test_none_is_refused_where_there_is_no_default(self, name: str, error: str) -> None:
        values = self.valid_fields()
        values[name] = None
        with pytest.raises(self.error(error)):
            self.model().model_validate(values)

    @pytest.mark.parametrize("name", ["reference", "company", "reporter", "kind", "status"])
    def test_a_missing_required_field_is_refused(self, name: str) -> None:
        values = self.valid_fields()
        del values[name]
        with pytest.raises((ValidationError, self.error("SEInvalidRequestItemException"))):
            self.model().model_validate(values)

    @pytest.mark.parametrize(
        ("name", "value", "error"),
        [
            ("reference", "", "SERequestItemInvalidReference"),
            ("reference", "   ", "SERequestItemInvalidReference"),
            ("reference", 3, "SERequestItemInvalidReference"),
            ("reference", True, "SERequestItemInvalidReference"),
            ("company", "", "SERequestItemInvalidCompany"),
            ("company", "   ", "SERequestItemInvalidCompany"),
            ("company", 3, "SERequestItemInvalidCompany"),
            ("company", True, "SERequestItemInvalidCompany"),
            ("reporter", "", "SERequestItemInvalidReporter"),
            ("reporter", "   ", "SERequestItemInvalidReporter"),
            ("reporter", 3, "SERequestItemInvalidReporter"),
            ("reporter", True, "SERequestItemInvalidReporter"),
            ("kind", "task", "SERequestItemInvalidKind"),
            ("kind", "", "SERequestItemInvalidKind"),
            ("kind", 3, "SERequestItemInvalidKind"),
            ("kind", True, "SERequestItemInvalidKind"),
            ("text", "", "SERequestItemInvalidText"),
            ("text", "   ", "SERequestItemInvalidText"),
            ("text", 3, "SERequestItemInvalidText"),
            ("text", True, "SERequestItemInvalidText"),
            ("status", "done", "SERequestItemInvalidStatus"),
            ("status", "", "SERequestItemInvalidStatus"),
            ("status", 3, "SERequestItemInvalidStatus"),
            ("status", True, "SERequestItemInvalidStatus"),
            ("private", "yes", "SERequestItemInvalidPrivate"),
            ("private", 1, "SERequestItemInvalidPrivate"),
            ("private", "true", "SERequestItemInvalidPrivate"),
            ("private", 0, "SERequestItemInvalidPrivate"),
            ("issue", 0, "SERequestItemInvalidIssue"),
            ("issue", -1, "SERequestItemInvalidIssue"),
            ("issue", True, "SERequestItemInvalidIssue"),
            ("issue", "7", "SERequestItemInvalidIssue"),
            ("issue", 1.5, "SERequestItemInvalidIssue"),
            ("state", "Closed", "SERequestItemInvalidState"),
            ("state", "", "SERequestItemInvalidState"),
            ("state", 3, "SERequestItemInvalidState"),
            ("examples", "text", "SERequestItemInvalidExamples"),
            ("examples", [""], "SERequestItemInvalidExamples"),
            ("examples", [3], "SERequestItemInvalidExamples"),
            ("case_state", "opened", "SERequestItemInvalidCaseState"),
            ("case_state", 3, "SERequestItemInvalidCaseState"),
        ],
    )
    def test_rejects_bad_values(self, name: str, value: JsonValue, error: str) -> None:
        values = self.valid_fields()
        values[name] = value
        with pytest.raises(self.error(error)):
            self.model().model_validate(values)

    @pytest.mark.parametrize(
        "error",
        [
            "SERequestItemInvalidReference",
            "SERequestItemInvalidCompany",
            "SERequestItemInvalidReporter",
            "SERequestItemInvalidKind",
            "SERequestItemInvalidText",
            "SERequestItemInvalidStatus",
            "SERequestItemInvalidPrivate",
            "SERequestItemInvalidIssue",
            "SERequestItemInvalidState",
            "SERequestItemInvalidExamples",
            "SERequestItemInvalidCaseState",
        ],
    )
    def test_every_field_error_shares_the_base_exception(self, error: str) -> None:
        assert issubclass(self.error(error), self.error("SEInvalidRequestItemException"))

    def test_rejects_unknown_keys(self) -> None:
        values = self.valid_fields()
        values["extra"] = "x"
        with pytest.raises(ValidationError):
            self.model().model_validate(values)

    def test_round_trip(self) -> None:
        built = self.model().model_validate(self.valid_fields())
        assert self.model().model_validate(built.model_dump()) == built
        assert self.model().model_validate_json(built.model_dump_json()) == built

    def private_values(self) -> Dict[str, JsonValue]:
        values = self.valid_fields()
        values["private"] = True
        values["text"] = None
        values["issue"] = None
        values["examples"] = []
        values["case_state"] = "reported"
        return values

    @pytest.mark.parametrize("extra", [{"text": "Anything"}, {"issue": 5}, {"examples": ["An example."]}])
    def test_a_private_request_holds_no_text_no_issue_and_no_example(self, extra: Dict[str, JsonValue]) -> None:
        values = self.private_values()
        self.model().model_validate(values)
        values.update(extra)
        with pytest.raises(self.error("SERequestItemPrivateWithDetails")):
            self.model().model_validate(values)

    @pytest.mark.parametrize("case_state", [None, "confirmed"])
    def test_a_private_request_is_reported_and_a_public_one_has_no_case_state(self, case_state: str) -> None:
        values = self.private_values()
        values["case_state"] = case_state
        with pytest.raises(self.error("SERequestItemInvalidCaseState")):
            self.model().model_validate(values)

    def test_a_public_request_has_no_case_state(self) -> None:
        values = self.valid_fields()
        values["case_state"] = "reported"
        with pytest.raises(self.error("SERequestItemInvalidCaseState")):
            self.model().model_validate(values)

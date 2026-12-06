from __future__ import annotations

from importlib import import_module
from typing import Dict, Type

import pytest
from pydantic import BaseModel, JsonValue, ValidationError


class TestUserTicketDetail:
    def model(self) -> Type[BaseModel]:
        model: Type[BaseModel] = import_module(
            "erp_models.schema.responses.github.user.ticket.detail.detail"
        ).UserTicketDetail
        return model

    def error(self, name: str) -> Type[Exception]:
        error: Type[Exception] = getattr(
            import_module("erp_models.schema.responses.github.user.ticket.detail.exceptions"), name
        )
        return error

    def valid_fields(self) -> Dict[str, JsonValue]:
        return {
            "issue": 6,
            "component_label": "USER-REPORTED-BUG",
            "reporters": 2,
            "state": "open",
            "feature": {"issue": 5, "label": "USER", "ticket": 6, "state": "active"},
            "triage": {"severity": "high", "priority": 2, "state": "late"},
        }

    def test_full_valid_construction(self) -> None:
        values = self.valid_fields()
        built = self.model().model_validate(values)
        assert built.model_dump(mode="json") == values

    def test_defaults(self) -> None:
        required: Dict[str, JsonValue] = {
            "issue": 6,
            "component_label": "USER-REPORTED-BUG",
            "reporters": 2,
            "feature": {"issue": 5, "label": "USER", "ticket": 6, "state": "active"},
            "triage": {"severity": "high", "priority": 2, "state": "late"},
        }
        defaults: Dict[str, JsonValue] = {"state": "open"}
        built = self.model().model_validate(required)
        assert built.model_dump(mode="json") == {**required, **defaults}

    @pytest.mark.parametrize("name", ["state"])
    def test_none_becomes_the_default(self, name: str) -> None:
        values = self.valid_fields()
        defaults: Dict[str, JsonValue] = {"state": "open"}
        values[name] = None
        built = self.model().model_validate(values)
        assert built.model_dump(mode="json")[name] == defaults[name]

    @pytest.mark.parametrize(
        ("name", "error"),
        [
            ("issue", "SEUserTicketDetailInvalidIssue"),
            ("component_label", "SEUserTicketDetailInvalidComponentLabel"),
            ("reporters", "SEUserTicketDetailInvalidReporters"),
            ("feature", "SEUserTicketDetailInvalidFeature"),
            ("triage", "SEUserTicketDetailInvalidTriage"),
        ],
    )
    def test_none_is_refused_where_there_is_no_default(self, name: str, error: str) -> None:
        values = self.valid_fields()
        values[name] = None
        with pytest.raises(self.error(error)):
            self.model().model_validate(values)

    @pytest.mark.parametrize("name", ["issue", "component_label", "reporters", "feature", "triage"])
    def test_a_missing_required_field_is_refused(self, name: str) -> None:
        values = self.valid_fields()
        del values[name]
        with pytest.raises((ValidationError, self.error("SEInvalidUserTicketDetailException"))):
            self.model().model_validate(values)

    @pytest.mark.parametrize(
        ("name", "value", "error"),
        [
            ("issue", 0, "SEUserTicketDetailInvalidIssue"),
            ("issue", -1, "SEUserTicketDetailInvalidIssue"),
            ("issue", True, "SEUserTicketDetailInvalidIssue"),
            ("issue", "7", "SEUserTicketDetailInvalidIssue"),
            ("issue", 1.5, "SEUserTicketDetailInvalidIssue"),
            ("component_label", "USER", "SEUserTicketDetailInvalidComponentLabel"),
            ("component_label", "", "SEUserTicketDetailInvalidComponentLabel"),
            ("component_label", 3, "SEUserTicketDetailInvalidComponentLabel"),
            ("component_label", True, "SEUserTicketDetailInvalidComponentLabel"),
            ("reporters", 0, "SEUserTicketDetailInvalidReporters"),
            ("reporters", -1, "SEUserTicketDetailInvalidReporters"),
            ("reporters", True, "SEUserTicketDetailInvalidReporters"),
            ("reporters", "2", "SEUserTicketDetailInvalidReporters"),
            ("reporters", 2.0, "SEUserTicketDetailInvalidReporters"),
            ("state", "active", "SEUserTicketDetailInvalidState"),
            ("state", "", "SEUserTicketDetailInvalidState"),
            ("state", 3, "SEUserTicketDetailInvalidState"),
            ("state", True, "SEUserTicketDetailInvalidState"),
            ("feature", "x", "SEUserTicketDetailInvalidFeature"),
            ("feature", 5, "SEUserTicketDetailInvalidFeature"),
            ("feature", True, "SEUserTicketDetailInvalidFeature"),
            ("feature", [], "SEUserTicketDetailInvalidFeature"),
            ("triage", "x", "SEUserTicketDetailInvalidTriage"),
            ("triage", 5, "SEUserTicketDetailInvalidTriage"),
            ("triage", True, "SEUserTicketDetailInvalidTriage"),
            ("triage", [], "SEUserTicketDetailInvalidTriage"),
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
            "SEUserTicketDetailInvalidIssue",
            "SEUserTicketDetailInvalidComponentLabel",
            "SEUserTicketDetailInvalidReporters",
            "SEUserTicketDetailInvalidState",
            "SEUserTicketDetailInvalidFeature",
            "SEUserTicketDetailInvalidTriage",
        ],
    )
    def test_every_field_error_shares_the_base_exception(self, error: str) -> None:
        assert issubclass(self.error(error), self.error("SEInvalidUserTicketDetailException"))

    def test_rejects_unknown_keys(self) -> None:
        values = self.valid_fields()
        values["extra"] = "x"
        with pytest.raises(ValidationError):
            self.model().model_validate(values)

    def test_round_trip(self) -> None:
        built = self.model().model_validate(self.valid_fields())
        assert self.model().model_validate(built.model_dump()) == built
        assert self.model().model_validate_json(built.model_dump_json()) == built

    def test_the_feature_is_bound_to_the_ticket_of_the_detail(self) -> None:
        values = self.valid_fields()
        values["feature"] = {"issue": 5, "label": "USER", "ticket": 99, "state": "active"}
        with pytest.raises(self.error("SEUserTicketDetailFeatureMismatch")):
            self.model().model_validate(values)

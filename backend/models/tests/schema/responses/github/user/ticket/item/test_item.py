from __future__ import annotations

from importlib import import_module
from typing import Dict, Type

import pytest
from pydantic import BaseModel, JsonValue, ValidationError


class TestUserTicketItem:
    def model(self) -> Type[BaseModel]:
        model: Type[BaseModel] = import_module(
            "erp_models.schema.responses.github.user.ticket.item.item"
        ).UserTicketItem
        return model

    def error(self, name: str) -> Type[Exception]:
        error: Type[Exception] = getattr(
            import_module("erp_models.schema.responses.github.user.ticket.item.exceptions"), name
        )
        return error

    def valid_fields(self) -> Dict[str, JsonValue]:
        return {"issue": 6, "component_label": "USER-REPORTED-BUG", "reporters": 2, "state": "open"}

    def test_full_valid_construction(self) -> None:
        values = self.valid_fields()
        built = self.model().model_validate(values)
        assert built.model_dump(mode="json") == values

    def test_defaults(self) -> None:
        required: Dict[str, JsonValue] = {"issue": 6, "component_label": "USER-REPORTED-BUG", "reporters": 2}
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
            ("issue", "SEUserTicketItemInvalidIssue"),
            ("component_label", "SEUserTicketItemInvalidComponentLabel"),
            ("reporters", "SEUserTicketItemInvalidReporters"),
        ],
    )
    def test_none_is_refused_where_there_is_no_default(self, name: str, error: str) -> None:
        values = self.valid_fields()
        values[name] = None
        with pytest.raises(self.error(error)):
            self.model().model_validate(values)

    @pytest.mark.parametrize("name", ["issue", "component_label", "reporters"])
    def test_a_missing_required_field_is_refused(self, name: str) -> None:
        values = self.valid_fields()
        del values[name]
        with pytest.raises((ValidationError, self.error("SEInvalidUserTicketItemException"))):
            self.model().model_validate(values)

    @pytest.mark.parametrize(
        ("name", "value", "error"),
        [
            ("issue", 0, "SEUserTicketItemInvalidIssue"),
            ("issue", -1, "SEUserTicketItemInvalidIssue"),
            ("issue", True, "SEUserTicketItemInvalidIssue"),
            ("issue", "7", "SEUserTicketItemInvalidIssue"),
            ("issue", 1.5, "SEUserTicketItemInvalidIssue"),
            ("component_label", "USER", "SEUserTicketItemInvalidComponentLabel"),
            ("component_label", "", "SEUserTicketItemInvalidComponentLabel"),
            ("component_label", 3, "SEUserTicketItemInvalidComponentLabel"),
            ("component_label", True, "SEUserTicketItemInvalidComponentLabel"),
            ("reporters", 0, "SEUserTicketItemInvalidReporters"),
            ("reporters", -1, "SEUserTicketItemInvalidReporters"),
            ("reporters", True, "SEUserTicketItemInvalidReporters"),
            ("reporters", "2", "SEUserTicketItemInvalidReporters"),
            ("reporters", 2.0, "SEUserTicketItemInvalidReporters"),
            ("state", "active", "SEUserTicketItemInvalidState"),
            ("state", "", "SEUserTicketItemInvalidState"),
            ("state", 3, "SEUserTicketItemInvalidState"),
            ("state", True, "SEUserTicketItemInvalidState"),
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
            "SEUserTicketItemInvalidIssue",
            "SEUserTicketItemInvalidComponentLabel",
            "SEUserTicketItemInvalidReporters",
            "SEUserTicketItemInvalidState",
        ],
    )
    def test_every_field_error_shares_the_base_exception(self, error: str) -> None:
        assert issubclass(self.error(error), self.error("SEInvalidUserTicketItemException"))

    def test_rejects_unknown_keys(self) -> None:
        values = self.valid_fields()
        values["extra"] = "x"
        with pytest.raises(ValidationError):
            self.model().model_validate(values)

    def test_round_trip(self) -> None:
        built = self.model().model_validate(self.valid_fields())
        assert self.model().model_validate(built.model_dump()) == built
        assert self.model().model_validate_json(built.model_dump_json()) == built

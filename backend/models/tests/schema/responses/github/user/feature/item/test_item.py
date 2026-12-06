from __future__ import annotations

from importlib import import_module
from typing import Dict, Type

import pytest
from pydantic import BaseModel, JsonValue, ValidationError


class TestUserFeatureItem:
    def model(self) -> Type[BaseModel]:
        model: Type[BaseModel] = import_module(
            "erp_models.schema.responses.github.user.feature.item.item"
        ).UserFeatureItem
        return model

    def error(self, name: str) -> Type[Exception]:
        error: Type[Exception] = getattr(
            import_module("erp_models.schema.responses.github.user.feature.item.exceptions"), name
        )
        return error

    def valid_fields(self) -> Dict[str, JsonValue]:
        return {"issue": 5, "label": "USER", "ticket": 6, "state": "active"}

    def test_full_valid_construction(self) -> None:
        values = self.valid_fields()
        built = self.model().model_validate(values)
        assert built.model_dump(mode="json") == values

    def test_defaults(self) -> None:
        required: Dict[str, JsonValue] = {"issue": 5, "label": "USER", "ticket": 6}
        defaults: Dict[str, JsonValue] = {"state": "active"}
        built = self.model().model_validate(required)
        assert built.model_dump(mode="json") == {**required, **defaults}

    @pytest.mark.parametrize("name", ["state"])
    def test_none_becomes_the_default(self, name: str) -> None:
        values = self.valid_fields()
        defaults: Dict[str, JsonValue] = {"state": "active"}
        values[name] = None
        built = self.model().model_validate(values)
        assert built.model_dump(mode="json")[name] == defaults[name]

    @pytest.mark.parametrize(
        ("name", "error"),
        [
            ("issue", "SEUserFeatureItemInvalidIssue"),
            ("label", "SEUserFeatureItemInvalidLabel"),
            ("ticket", "SEUserFeatureItemInvalidTicket"),
        ],
    )
    def test_none_is_refused_where_there_is_no_default(self, name: str, error: str) -> None:
        values = self.valid_fields()
        values[name] = None
        with pytest.raises(self.error(error)):
            self.model().model_validate(values)

    @pytest.mark.parametrize("name", ["issue", "label", "ticket"])
    def test_a_missing_required_field_is_refused(self, name: str) -> None:
        values = self.valid_fields()
        del values[name]
        with pytest.raises((ValidationError, self.error("SEInvalidUserFeatureItemException"))):
            self.model().model_validate(values)

    @pytest.mark.parametrize(
        ("name", "value", "error"),
        [
            ("issue", 0, "SEUserFeatureItemInvalidIssue"),
            ("issue", -1, "SEUserFeatureItemInvalidIssue"),
            ("issue", True, "SEUserFeatureItemInvalidIssue"),
            ("issue", "7", "SEUserFeatureItemInvalidIssue"),
            ("issue", 1.5, "SEUserFeatureItemInvalidIssue"),
            ("label", "USER-REPORTED-BUG", "SEUserFeatureItemInvalidLabel"),
            ("label", "", "SEUserFeatureItemInvalidLabel"),
            ("label", 3, "SEUserFeatureItemInvalidLabel"),
            ("label", True, "SEUserFeatureItemInvalidLabel"),
            ("ticket", 0, "SEUserFeatureItemInvalidTicket"),
            ("ticket", -1, "SEUserFeatureItemInvalidTicket"),
            ("ticket", True, "SEUserFeatureItemInvalidTicket"),
            ("ticket", "7", "SEUserFeatureItemInvalidTicket"),
            ("ticket", 1.5, "SEUserFeatureItemInvalidTicket"),
            ("state", "open", "SEUserFeatureItemInvalidState"),
            ("state", "", "SEUserFeatureItemInvalidState"),
            ("state", 3, "SEUserFeatureItemInvalidState"),
            ("state", True, "SEUserFeatureItemInvalidState"),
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
            "SEUserFeatureItemInvalidIssue",
            "SEUserFeatureItemInvalidLabel",
            "SEUserFeatureItemInvalidTicket",
            "SEUserFeatureItemInvalidState",
        ],
    )
    def test_every_field_error_shares_the_base_exception(self, error: str) -> None:
        assert issubclass(self.error(error), self.error("SEInvalidUserFeatureItemException"))

    def test_rejects_unknown_keys(self) -> None:
        values = self.valid_fields()
        values["extra"] = "x"
        with pytest.raises(ValidationError):
            self.model().model_validate(values)

    def test_round_trip(self) -> None:
        built = self.model().model_validate(self.valid_fields())
        assert self.model().model_validate(built.model_dump()) == built
        assert self.model().model_validate_json(built.model_dump_json()) == built

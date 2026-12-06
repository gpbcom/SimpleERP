from __future__ import annotations

from importlib import import_module
from typing import Dict, Type

import pytest
from pydantic import BaseModel, JsonValue, ValidationError


class TestTicketDraft:
    def model(self) -> Type[BaseModel]:
        model: Type[BaseModel] = import_module("erp_models.schema.responses.github.user.ticket.draft.draft").TicketDraft
        return model

    def error(self, name: str) -> Type[Exception]:
        error: Type[Exception] = getattr(
            import_module("erp_models.schema.responses.github.user.ticket.draft.exceptions"), name
        )
        return error

    def valid_fields(self) -> Dict[str, JsonValue]:
        return {
            "reference": "sub-0001",
            "component_label": "USER-REPORTED-BUG",
            "labels": ["USER-REPORTED-BUG", "needs-maintainer-approval"],
            "reporter": "Ada",
        }

    def test_full_valid_construction(self) -> None:
        values = self.valid_fields()
        built = self.model().model_validate(values)
        assert built.model_dump(mode="json") == values

    @pytest.mark.parametrize(
        ("name", "error"),
        [
            ("reference", "SETicketDraftInvalidReference"),
            ("component_label", "SETicketDraftInvalidComponentLabel"),
            ("labels", "SETicketDraftInvalidLabels"),
            ("reporter", "SETicketDraftInvalidReporter"),
        ],
    )
    def test_none_is_refused_where_there_is_no_default(self, name: str, error: str) -> None:
        values = self.valid_fields()
        values[name] = None
        with pytest.raises(self.error(error)):
            self.model().model_validate(values)

    @pytest.mark.parametrize("name", ["reference", "component_label", "labels", "reporter"])
    def test_a_missing_required_field_is_refused(self, name: str) -> None:
        values = self.valid_fields()
        del values[name]
        with pytest.raises((ValidationError, self.error("SEInvalidTicketDraftException"))):
            self.model().model_validate(values)

    @pytest.mark.parametrize(
        ("name", "value", "error"),
        [
            ("reference", "", "SETicketDraftInvalidReference"),
            ("reference", "   ", "SETicketDraftInvalidReference"),
            ("reference", 3, "SETicketDraftInvalidReference"),
            ("reference", True, "SETicketDraftInvalidReference"),
            ("component_label", "USER", "SETicketDraftInvalidComponentLabel"),
            ("component_label", "", "SETicketDraftInvalidComponentLabel"),
            ("component_label", 3, "SETicketDraftInvalidComponentLabel"),
            ("component_label", True, "SETicketDraftInvalidComponentLabel"),
            ("labels", "USER", "SETicketDraftInvalidLabels"),
            ("labels", 3, "SETicketDraftInvalidLabels"),
            ("labels", [], "SETicketDraftInvalidLabels"),
            ("labels", [""], "SETicketDraftInvalidLabels"),
            ("labels", [1], "SETicketDraftInvalidLabels"),
            ("reporter", "", "SETicketDraftInvalidReporter"),
            ("reporter", "   ", "SETicketDraftInvalidReporter"),
            ("reporter", 3, "SETicketDraftInvalidReporter"),
            ("reporter", True, "SETicketDraftInvalidReporter"),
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
            "SETicketDraftInvalidReference",
            "SETicketDraftInvalidComponentLabel",
            "SETicketDraftInvalidLabels",
            "SETicketDraftInvalidReporter",
        ],
    )
    def test_every_field_error_shares_the_base_exception(self, error: str) -> None:
        assert issubclass(self.error(error), self.error("SEInvalidTicketDraftException"))

    def test_rejects_unknown_keys(self) -> None:
        values = self.valid_fields()
        values["extra"] = "x"
        with pytest.raises(ValidationError):
            self.model().model_validate(values)

    def test_round_trip(self) -> None:
        built = self.model().model_validate(self.valid_fields())
        assert self.model().model_validate(built.model_dump()) == built
        assert self.model().model_validate_json(built.model_dump_json()) == built

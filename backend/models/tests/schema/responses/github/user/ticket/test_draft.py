from __future__ import annotations

import json
from importlib import import_module
from typing import Dict, Type

import pytest
from pydantic import BaseModel, JsonValue, ValidationError

from erp_models.base.opaque_id import OpaqueId
from erp_models.ids.company_id import CompanyId
from erp_models.ids.record_id import RecordId


class TestTicketDraft:
    def model(self) -> Type[BaseModel]:
        model: Type[BaseModel] = import_module("erp_models.schema.responses.github.user.ticket.draft").TicketDraft
        return model

    def error(self, name: str) -> Type[Exception]:
        error: Type[Exception] = getattr(
            import_module("erp_models.schema.responses.github.user.ticket.exceptions"), name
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

    @pytest.mark.parametrize(
        ("field", "kind"),
        [
            ("reference", RecordId),
        ],
    )
    def test_an_id_is_built_from_a_text_a_record_or_an_instance(self, field: str, kind: Type[OpaqueId]) -> None:
        text = self.sample_ids()[field]
        expected = kind(value=text)
        for given in (text, {"value": text}, expected):
            built = self.model().model_validate({**self.valid_fields(), field: given})
            assert getattr(built, field) == expected
            assert type(getattr(built, field)) is kind

    @pytest.mark.parametrize(
        ("field", "kind"),
        [
            ("reference", RecordId),
        ],
    )
    def test_an_id_is_written_as_its_text(self, field: str, kind: Type[OpaqueId]) -> None:
        text = self.sample_ids()[field]
        built = self.model().model_validate({**self.valid_fields(), field: text})
        assert built.model_dump()[field] == text
        assert built.model_dump(mode="json")[field] == text
        assert json.loads(built.model_dump_json())[field] == text
        assert self.model().model_validate_json(built.model_dump_json()) == built

    @pytest.mark.parametrize(
        ("field", "kind", "error_name"),
        [
            ("reference", RecordId, "SETicketDraftInvalidReference"),
        ],
    )
    def test_an_id_of_another_kind_is_refused_with_the_field_exception(
        self, field: str, kind: Type[OpaqueId], error_name: str
    ) -> None:
        other = RecordId if kind is CompanyId else CompanyId
        with pytest.raises(self.error(error_name)):
            self.model().model_validate({**self.valid_fields(), field: other(value=self.sample_ids()[field])})

    def sample_ids(self) -> Dict[str, str]:
        return {"reference": "sub-0007"}

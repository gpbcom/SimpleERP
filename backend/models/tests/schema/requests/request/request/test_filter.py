from __future__ import annotations

import json
from importlib import import_module
from typing import Dict, Type

import pytest
from pydantic import BaseModel, JsonValue

from erp_models.base.opaque_id import OpaqueId
from erp_models.ids.company_id import CompanyId
from erp_models.ids.record_id import RecordId


class TestRequestFilter:
    def model(self) -> Type[BaseModel]:
        model: Type[BaseModel] = import_module("erp_models.schema.requests.request.request.filter").RequestFilter
        return model

    def error(self, name: str) -> Type[Exception]:
        error: Type[Exception] = getattr(import_module("erp_models.paging.exceptions"), name)
        return error

    def valid_fields(self) -> Dict[str, JsonValue]:
        return {"cursor": "bzI=", "limit": 20, "view": "all", "company": "Acme", "kind": "bug", "state": "Active"}

    def test_the_fields_are_the_query_parameters_in_their_order(self) -> None:
        assert list(self.model().model_fields) == ["cursor", "limit", "view", "company", "kind", "state"]

    def test_defaults(self) -> None:
        assert self.model().model_validate({}).model_dump(mode="json") == {
            "cursor": None,
            "limit": 50,
            "view": None,
            "company": None,
            "kind": None,
            "state": None,
        }

    def test_full_valid_construction(self) -> None:
        assert self.model().model_validate(self.valid_fields()).model_dump(mode="json") == self.valid_fields()

    def test_the_limit_is_read_from_its_query_text(self) -> None:
        assert self.model().model_validate({"limit": "7"}).model_dump()["limit"] == 7

    @pytest.mark.parametrize("value", ["", " late ", "  "])
    def test_a_text_is_kept_as_it_was_sent(self, value: str) -> None:
        assert self.model().model_validate({"view": value}).model_dump()["view"] == value

    @pytest.mark.parametrize(
        ("name", "default"),
        [("cursor", None), ("limit", 50), ("view", None), ("company", None), ("kind", None), ("state", None)],
    )
    def test_none_becomes_the_default(self, name: str, default: JsonValue) -> None:
        values = self.valid_fields()
        values[name] = None
        assert self.model().model_validate(values).model_dump(mode="json")[name] == default

    @pytest.mark.parametrize(
        ("name", "value", "error"),
        [
            ("cursor", 5, "SEPageFilterInvalidCursor"),
            ("cursor", True, "SEPageFilterInvalidCursor"),
            ("cursor", ["a"], "SEPageFilterInvalidCursor"),
            ("limit", True, "SEPageFilterInvalidLimit"),
            ("limit", 1.5, "SEPageFilterInvalidLimit"),
            ("limit", [5], "SEPageFilterInvalidLimit"),
            ("view", 5, "SEPageFilterInvalidView"),
            ("view", True, "SEPageFilterInvalidView"),
            ("view", ["a"], "SEPageFilterInvalidView"),
            ("company", 5, "SERequestFilterInvalidCompany"),
            ("company", True, "SERequestFilterInvalidCompany"),
            ("company", ["a"], "SERequestFilterInvalidCompany"),
            ("kind", 5, "SERequestFilterInvalidKind"),
            ("kind", True, "SERequestFilterInvalidKind"),
            ("kind", ["a"], "SERequestFilterInvalidKind"),
            ("state", 5, "SERequestFilterInvalidState"),
            ("state", True, "SERequestFilterInvalidState"),
            ("state", ["a"], "SERequestFilterInvalidState"),
        ],
    )
    def test_rejects_bad_values(self, name: str, value: JsonValue, error: str) -> None:
        values = self.valid_fields()
        values[name] = value
        with pytest.raises(self.error(error)):
            self.model().model_validate(values)

    def test_every_field_error_shares_the_base_exception_of_the_filters(self) -> None:
        assert issubclass(self.error("SEInvalidRequestFilterException"), self.error("SEInvalidPageFilterException"))

    def test_ignores_unknown_keys(self) -> None:
        values = self.valid_fields()
        values["unknown"] = "x"
        assert self.model().model_validate(values).model_dump(mode="json") == self.valid_fields()

    def test_the_filters_are_the_filter_fields_that_were_sent(self) -> None:
        assert self.model().model_validate(self.valid_fields()).filters == {
            "company": "Acme",
            "kind": "bug",
            "state": "Active",
        }
        assert self.model().model_validate({}).filters == {}

    def test_round_trip(self) -> None:
        built = self.model().model_validate(self.valid_fields())
        assert self.model().model_validate(built.model_dump()) == built
        assert self.model().model_validate_json(built.model_dump_json()) == built

    @pytest.mark.parametrize(
        ("field", "kind"),
        [
            ("company", CompanyId),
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
            ("company", CompanyId),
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
            ("company", CompanyId, "SERequestFilterInvalidCompany"),
        ],
    )
    def test_an_id_of_another_kind_is_refused_with_the_field_exception(
        self, field: str, kind: Type[OpaqueId], error_name: str
    ) -> None:
        other = RecordId if kind is CompanyId else CompanyId
        with pytest.raises(self.error(error_name)):
            self.model().model_validate({**self.valid_fields(), field: other(value=self.sample_ids()[field])})

    @pytest.mark.parametrize(
        ("field", "kind"),
        [
            ("company", CompanyId),
        ],
    )
    def test_an_absent_optional_id_stays_none(self, field: str, kind: Type[OpaqueId]) -> None:
        built = self.model().model_validate({**self.valid_fields(), field: None})
        assert getattr(built, field) is None

    def sample_ids(self) -> Dict[str, str]:
        return {"company": "C-7"}

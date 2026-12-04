from __future__ import annotations

from importlib import import_module
from typing import Dict, Type

import pytest
from pydantic import BaseModel, JsonValue


class TestRequestFilter:
    def model(self) -> Type[BaseModel]:
        model: Type[BaseModel] = import_module("erp_models.schema.requests.request_filter.request_filter").RequestFilter
        return model

    def error(self, name: str) -> Type[Exception]:
        error: Type[Exception] = getattr(import_module("erp_models.paging.page_filter.exceptions"), name)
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

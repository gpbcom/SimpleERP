from __future__ import annotations

from importlib import import_module
from typing import Dict, Type

import pytest
from pydantic import BaseModel, JsonValue, ValidationError


class TestListPage:
    def model(self) -> Type[BaseModel]:
        model: Type[BaseModel] = import_module("erp_models.paging.list_page.list_page").ListPage
        return model

    def error(self, name: str) -> Type[Exception]:
        error: Type[Exception] = getattr(import_module("erp_models.paging.list_page.exceptions"), name)
        return error

    def valid_fields(self) -> Dict[str, JsonValue]:
        return {
            "items": [{"issue": 5}],
            "next_cursor": "abc",
            "total": 51,
            "facets": {"state": {"active": 51}},
        }

    def test_a_list_page_has_the_cursor_page_fields_with_a_total_and_facets(self) -> None:
        assert set(self.model().model_fields) == {"items", "next_cursor", "total", "facets"}

    def test_defaults(self) -> None:
        built = self.model().model_validate({})
        assert built.model_dump(mode="json") == {"items": [], "next_cursor": None, "total": 0, "facets": {}}

    def test_full_valid_construction(self) -> None:
        built = self.model().model_validate(self.valid_fields())
        assert built.model_dump(mode="json") == self.valid_fields()

    @pytest.mark.parametrize(("name", "default"), [("total", 0), ("facets", {})])
    def test_none_becomes_the_default(self, name: str, default: JsonValue) -> None:
        values = self.valid_fields()
        values[name] = None
        built = self.model().model_validate(values)
        assert built.model_dump(mode="json")[name] == default

    @pytest.mark.parametrize(
        ("name", "value", "error"),
        [
            ("total", -1, "SEListPageInvalidTotal"),
            ("total", True, "SEListPageInvalidTotal"),
            ("total", "3", "SEListPageInvalidTotal"),
            ("total", 1.5, "SEListPageInvalidTotal"),
            ("facets", "state", "SEListPageInvalidFacets"),
            ("facets", [], "SEListPageInvalidFacets"),
            ("facets", {"state": 3}, "SEListPageInvalidFacets"),
            ("facets", {"state": {"active": -1}}, "SEListPageInvalidFacets"),
            ("facets", {"state": {"active": True}}, "SEListPageInvalidFacets"),
            ("facets", {"state": {"active": "3"}}, "SEListPageInvalidFacets"),
        ],
    )
    def test_rejects_bad_values(self, name: str, value: JsonValue, error: str) -> None:
        values = self.valid_fields()
        values[name] = value
        with pytest.raises(self.error(error)):
            self.model().model_validate(values)

    @pytest.mark.parametrize("error", ["SEListPageInvalidTotal", "SEListPageInvalidFacets"])
    def test_every_field_error_shares_the_base_exception(self, error: str) -> None:
        assert issubclass(self.error(error), self.error("SEInvalidListPageException"))

    def test_rejects_unknown_keys(self) -> None:
        values = self.valid_fields()
        values["extra"] = "x"
        with pytest.raises(ValidationError):
            self.model().model_validate(values)

    def test_the_last_page_has_no_cursor(self) -> None:
        values = self.valid_fields()
        values["next_cursor"] = None
        built = self.model().model_validate(values)
        assert built.model_dump(mode="json")["next_cursor"] is None

    def test_round_trip(self) -> None:
        built = self.model().model_validate(self.valid_fields())
        assert self.model().model_validate(built.model_dump()) == built
        assert self.model().model_validate_json(built.model_dump_json()) == built

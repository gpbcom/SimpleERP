from __future__ import annotations

from typing import Dict, Type

import pytest
from pydantic import BaseModel, JsonValue, ValidationError

from erp_models.schema.responses.spend.request_costs.request_costs import RequestCosts
from erp_models.schema.responses.spend.request_costs_page.exceptions import (
    SEInvalidRequestCostsPageException,
    SERequestCostsPageInvalidItems,
    SERequestCostsPageInvalidPage,
    SERequestCostsPageInvalidSize,
    SERequestCostsPageInvalidTotal,
)
from erp_models.schema.responses.spend.request_costs_page.request_costs_page import RequestCostsPage


class TestRequestCostsPage:
    def item_fields(self) -> Dict[str, JsonValue]:
        return {"request": 12, "total_eur": "0.00"}

    def valid_fields(self) -> Dict[str, JsonValue]:
        return {"items": [self.item_fields()], "page": 2, "size": RequestCostsPage.SIZE_MIN, "total": 51}

    def test_a_page_is_a_pydantic_model(self) -> None:
        assert issubclass(RequestCostsPage, BaseModel)

    def test_the_size_bounds_are_ordered_class_variables(self) -> None:
        assert 1 <= RequestCostsPage.SIZE_MIN <= RequestCostsPage.SIZE_MAX
        assert "SIZE_MIN" not in RequestCostsPage.model_fields
        assert "SIZE_MAX" not in RequestCostsPage.model_fields

    def test_defaults(self) -> None:
        built = RequestCostsPage.model_validate({})
        assert built.items == []
        assert (built.page, built.total) == (1, 0)
        assert RequestCostsPage.SIZE_MIN <= built.size <= RequestCostsPage.SIZE_MAX

    def test_full_valid_construction(self) -> None:
        built = RequestCostsPage.model_validate(self.valid_fields())
        assert built.items == [RequestCosts.model_validate(self.item_fields())]
        assert (built.page, built.size, built.total) == (2, RequestCostsPage.SIZE_MIN, 51)

    @pytest.mark.parametrize("name", ["items", "page", "size", "total"])
    def test_none_becomes_the_default(self, name: str) -> None:
        fields = self.valid_fields()
        fields[name] = None
        assert getattr(RequestCostsPage.model_validate(fields), name) == getattr(
            RequestCostsPage.model_validate({}), name
        )

    @pytest.mark.parametrize(
        ("name", "value", "error"),
        [
            ("items", "costs", SERequestCostsPageInvalidItems),
            ("items", {}, SERequestCostsPageInvalidItems),
            ("items", [3], SERequestCostsPageInvalidItems),
            ("page", 0, SERequestCostsPageInvalidPage),
            ("page", -1, SERequestCostsPageInvalidPage),
            ("page", True, SERequestCostsPageInvalidPage),
            ("page", "2", SERequestCostsPageInvalidPage),
            ("size", 0, SERequestCostsPageInvalidSize),
            ("size", -5, SERequestCostsPageInvalidSize),
            ("size", True, SERequestCostsPageInvalidSize),
            ("size", "25", SERequestCostsPageInvalidSize),
            ("total", -1, SERequestCostsPageInvalidTotal),
            ("total", False, SERequestCostsPageInvalidTotal),
            ("total", "3", SERequestCostsPageInvalidTotal),
            ("total", 1.5, SERequestCostsPageInvalidTotal),
        ],
    )
    def test_rejects_bad_values(self, name: str, value: JsonValue, error: Type[Exception]) -> None:
        fields = self.valid_fields()
        fields[name] = value
        with pytest.raises(error):
            RequestCostsPage.model_validate(fields)

    def test_a_size_below_the_minimum_is_refused(self) -> None:
        fields = self.valid_fields()
        fields["size"] = RequestCostsPage.SIZE_MIN - 1
        with pytest.raises(SERequestCostsPageInvalidSize):
            RequestCostsPage.model_validate(fields)

    def test_a_size_above_the_maximum_is_refused(self) -> None:
        fields = self.valid_fields()
        fields["size"] = RequestCostsPage.SIZE_MAX + 1
        with pytest.raises(SERequestCostsPageInvalidSize):
            RequestCostsPage.model_validate(fields)

    def test_the_maximum_size_is_accepted(self) -> None:
        fields = self.valid_fields()
        fields["size"] = RequestCostsPage.SIZE_MAX
        assert RequestCostsPage.model_validate(fields).size == RequestCostsPage.SIZE_MAX

    @pytest.mark.parametrize(
        "error",
        [
            SERequestCostsPageInvalidItems,
            SERequestCostsPageInvalidPage,
            SERequestCostsPageInvalidSize,
            SERequestCostsPageInvalidTotal,
        ],
    )
    def test_every_field_exception_shares_the_model_base(self, error: Type[Exception]) -> None:
        assert issubclass(error, SEInvalidRequestCostsPageException)

    def test_rejects_unknown_keys(self) -> None:
        fields = self.valid_fields()
        fields["extra"] = "x"
        with pytest.raises(ValidationError):
            RequestCostsPage.model_validate(fields)

    def test_it_is_frozen(self) -> None:
        built = RequestCostsPage.model_validate({})
        with pytest.raises(ValidationError):
            built.total = 3

    def test_round_trip(self) -> None:
        built = RequestCostsPage.model_validate(self.valid_fields())
        assert RequestCostsPage.model_validate(built.model_dump()) == built
        assert RequestCostsPage.model_validate(built.model_dump(mode="json")) == built
        assert RequestCostsPage.model_validate_json(built.model_dump_json()) == built

from __future__ import annotations

from typing import Dict, Type

import pytest
from pydantic import JsonValue, ValidationError

from erp_models.ids.company_id import CompanyId
from erp_models.paging.exceptions import (
    SEInvalidListingQueryException,
    SEListingQueryInvalidCompany,
    SEListingQueryInvalidFilters,
    SEListingQueryInvalidLimit,
    SEListingQueryInvalidOffset,
    SEListingQueryInvalidView,
)
from erp_models.paging.listing_query import ListingQuery
from erp_models.schema.requests.github.read.enums import ReadView


class TestListingQuery:
    """The tests of ``ListingQuery``."""

    def test_defaults(self) -> None:
        """Check that by default there is no view and no company, no filters, an offset of 0 and a limit of 50."""
        query = ListingQuery()
        assert query.view is None
        assert query.company is None
        assert query.filters == {}
        assert query.offset == 0
        assert query.limit == 50

    def test_full_valid_construction(self) -> None:
        """Check that every field is kept, with the company read as a ``CompanyId``."""
        query = ListingQuery(view=ReadView.OPEN, company="acme", filters={"state": "open"}, offset=100, limit=200)
        assert query.view is ReadView.OPEN
        assert query.company == CompanyId(value="acme")
        assert query.filters == {"state": "open"}
        assert query.offset == 100
        assert query.limit == 200

    @pytest.mark.parametrize("name", ["view", "company", "filters", "offset", "limit"])
    def test_none_becomes_the_default(self, name: str) -> None:
        """Check that giving ``None`` for a field gives its default.

        Args:
            name (str): The name of the field.
        """
        values: Dict[str, JsonValue] = {name: None}
        assert getattr(ListingQuery.model_validate(values), name) == getattr(ListingQuery(), name)

    def test_a_view_value_is_accepted(self) -> None:
        """Check that the text ``needs-attention`` is read as the view ``NEEDS_ATTENTION``."""
        assert ListingQuery.model_validate({"view": "needs-attention"}).view is ReadView.NEEDS_ATTENTION

    @pytest.mark.parametrize(("name", "value"), [("offset", 0), ("limit", 1), ("limit", 200)])
    def test_a_number_on_its_bound_is_accepted(self, name: str, value: int) -> None:
        """Check that the lowest offset and the lowest and highest limit are accepted.

        Args:
            name (str): The name of the field.
            value (int): The number on its bound.
        """
        assert getattr(ListingQuery.model_validate({name: value}), name) == value

    @pytest.mark.parametrize(
        ("name", "value", "error"),
        [
            ("view", "everything", SEListingQueryInvalidView),
            ("view", "", SEListingQueryInvalidView),
            ("view", 3, SEListingQueryInvalidView),
            ("view", True, SEListingQueryInvalidView),
            ("company", "", SEListingQueryInvalidCompany),
            ("company", "   ", SEListingQueryInvalidCompany),
            ("company", 5, SEListingQueryInvalidCompany),
            ("filters", "state=open", SEListingQueryInvalidFilters),
            ("filters", ["state"], SEListingQueryInvalidFilters),
            ("filters", {"state": 3}, SEListingQueryInvalidFilters),
            ("filters", {"state": None}, SEListingQueryInvalidFilters),
            ("offset", -1, SEListingQueryInvalidOffset),
            ("offset", True, SEListingQueryInvalidOffset),
            ("offset", 1.5, SEListingQueryInvalidOffset),
            ("offset", [1], SEListingQueryInvalidOffset),
            ("limit", 0, SEListingQueryInvalidLimit),
            ("limit", 201, SEListingQueryInvalidLimit),
            ("limit", True, SEListingQueryInvalidLimit),
            ("limit", 1.5, SEListingQueryInvalidLimit),
            ("limit", [5], SEListingQueryInvalidLimit),
        ],
    )
    def test_rejects_bad_values(self, name: str, value: JsonValue, error: Type[Exception]) -> None:
        """Check that a bad value raises the exception of its field, which belongs to the family of the model.

        Args:
            name (str): The name of the field.
            value (JsonValue): The bad value.
            error (Type[Exception]): The exception expected.
        """
        values: Dict[str, JsonValue] = {name: value}
        with pytest.raises(error) as raised:
            ListingQuery.model_validate(values)
        assert isinstance(raised.value, SEInvalidListingQueryException)

    @pytest.mark.parametrize(
        "error",
        [
            SEListingQueryInvalidCompany,
            SEListingQueryInvalidFilters,
            SEListingQueryInvalidLimit,
            SEListingQueryInvalidOffset,
            SEListingQueryInvalidView,
        ],
    )
    def test_every_field_exception_shares_the_model_base(self, error: Type[Exception]) -> None:
        """Check that each field exception is a subclass of the model base exception.

        Args:
            error (Type[Exception]): The exception expected.
        """
        assert issubclass(error, SEInvalidListingQueryException)

    def test_the_model_is_frozen(self) -> None:
        """Check that assigning the limit of the frozen model raises a validation error."""
        query = ListingQuery()
        with pytest.raises(ValidationError):
            query.limit = 10  # type: ignore[misc]

    def test_rejects_unknown_keys(self) -> None:
        """Check that an unknown key is refused."""
        with pytest.raises(ValidationError):
            ListingQuery.model_validate({"unknown": 1})

    def test_round_trip(self) -> None:
        """Check that the query is written with the company and the view as texts and rebuilt equal."""
        query = ListingQuery(view=ReadView.ALL, company="acme", filters={"state": "open"}, offset=5, limit=20)
        dumped = query.model_dump(mode="json")
        assert dumped["company"] == "acme"
        assert dumped["view"] == "all"
        assert ListingQuery.model_validate(dumped) == query
        assert ListingQuery.model_validate_json(query.model_dump_json()) == query

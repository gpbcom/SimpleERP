from __future__ import annotations

from typing import Dict, Type

import pytest
from pydantic import JsonValue, ValidationError

from erp_models.paging.exceptions import (
    SEInvalidListingCountsException,
    SEListingCountsInvalidFacets,
    SEListingCountsInvalidTotal,
)
from erp_models.paging.listing_counts import ListingCounts


class TestListingCounts:
    """The tests of ``ListingCounts``."""

    def test_defaults(self) -> None:
        """Check that the total is zero and the facets are empty by default."""
        counts = ListingCounts()
        assert counts.total == 0
        assert counts.facets == {}

    def test_full_valid_construction(self) -> None:
        """Check that a total and its facets are kept."""
        counts = ListingCounts(total=12, facets={"state": {"open": 7, "closed": 5}})
        assert counts.total == 12
        assert counts.facets == {"state": {"open": 7, "closed": 5}}

    @pytest.mark.parametrize("name", ["total", "facets"])
    def test_none_becomes_the_default(self, name: str) -> None:
        """Check that giving ``None`` for a field gives its default.

        Args:
            name (str): The name of the field.
        """
        values: Dict[str, JsonValue] = {name: None}
        assert getattr(ListingCounts.model_validate(values), name) == getattr(ListingCounts(), name)

    @pytest.mark.parametrize(
        ("name", "value", "error"),
        [
            ("total", -1, SEListingCountsInvalidTotal),
            ("total", True, SEListingCountsInvalidTotal),
            ("total", 1.5, SEListingCountsInvalidTotal),
            ("total", "3", SEListingCountsInvalidTotal),
            ("facets", "state", SEListingCountsInvalidFacets),
            ("facets", ["state"], SEListingCountsInvalidFacets),
            ("facets", {"state": 3}, SEListingCountsInvalidFacets),
            ("facets", {"state": {"open": -1}}, SEListingCountsInvalidFacets),
            ("facets", {"state": {"open": True}}, SEListingCountsInvalidFacets),
            ("facets", {"state": {"open": "7"}}, SEListingCountsInvalidFacets),
        ],
    )
    def test_rejects_bad_values(self, name: str, value: JsonValue, error: Type[Exception]) -> None:
        """Check that a bad total or bad facets raise the exception of their field, of the model family.

        Args:
            name (str): The name of the field.
            value (JsonValue): The bad value.
            error (Type[Exception]): The exception expected.
        """
        values: Dict[str, JsonValue] = {name: value}
        with pytest.raises(error) as raised:
            ListingCounts.model_validate(values)
        assert isinstance(raised.value, SEInvalidListingCountsException)

    @pytest.mark.parametrize("error", [SEListingCountsInvalidFacets, SEListingCountsInvalidTotal])
    def test_every_field_exception_shares_the_model_base(self, error: Type[Exception]) -> None:
        """Check that each field exception is a subclass of the model base exception.

        Args:
            error (Type[Exception]): The exception expected.
        """
        assert issubclass(error, SEInvalidListingCountsException)

    def test_the_model_is_frozen(self) -> None:
        """Check that assigning the total of the frozen model raises a validation error."""
        counts = ListingCounts()
        with pytest.raises(ValidationError):
            counts.total = 3  # type: ignore[misc]

    def test_rejects_unknown_keys(self) -> None:
        """Check that an unknown key is refused."""
        with pytest.raises(ValidationError):
            ListingCounts.model_validate({"unknown": 1})

    def test_round_trip(self) -> None:
        """Check that the counts are rebuilt equal from their dictionary and from their JSON."""
        counts = ListingCounts(total=4, facets={"state": {"open": 4}})
        assert ListingCounts.model_validate(counts.model_dump()) == counts
        assert ListingCounts.model_validate_json(counts.model_dump_json()) == counts

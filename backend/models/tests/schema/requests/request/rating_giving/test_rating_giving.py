from __future__ import annotations

import pytest
from pydantic import JsonValue, ValidationError

from erp_models.schema.requests.request.rating_giving.exceptions import (
    SEInvalidRatingGivingException,
    SERatingGivingInvalidRating,
)
from erp_models.schema.requests.request.rating_giving.rating_giving import RatingGiving


class TestRatingGiving:
    def test_defaults(self) -> None:
        assert RatingGiving.model_validate({"rating": 4}).rating == 4

    @pytest.mark.parametrize("bound", [RatingGiving.RATING_MIN, RatingGiving.RATING_MAX])
    def test_full_valid_construction(self, bound: int) -> None:
        assert RatingGiving.model_validate({"rating": bound}).model_dump() == {"rating": bound}

    def test_none_becomes_the_default(self) -> None:
        with pytest.raises(SERatingGivingInvalidRating):
            RatingGiving.model_validate({"rating": None})

    @pytest.mark.parametrize("value", [None, 0, 6, -1, True, "4", 3.5, [4]])
    def test_rejects_bad_values(self, value: JsonValue) -> None:
        with pytest.raises(SERatingGivingInvalidRating):
            RatingGiving.model_validate({"rating": value})

    @pytest.mark.parametrize("below", [True, False])
    def test_a_rating_outside_its_bounds_is_refused(self, below: bool) -> None:
        value = RatingGiving.RATING_MIN - 1 if below else RatingGiving.RATING_MAX + 1
        with pytest.raises(SERatingGivingInvalidRating):
            RatingGiving.model_validate({"rating": value})

    def test_a_missing_rating_is_refused(self) -> None:
        with pytest.raises(ValidationError):
            RatingGiving.model_validate({})

    def test_every_field_error_shares_the_base_exception(self) -> None:
        assert issubclass(SERatingGivingInvalidRating, SEInvalidRatingGivingException)
        assert issubclass(SEInvalidRatingGivingException, Exception)

    def test_rejects_unknown_keys(self) -> None:
        with pytest.raises(ValidationError):
            RatingGiving.model_validate({"rating": 4, "company": "acme"})

    def test_the_model_is_frozen(self) -> None:
        built = RatingGiving.model_validate({"rating": 4})
        with pytest.raises(ValidationError):
            built.rating = 2

    def test_round_trip(self) -> None:
        built = RatingGiving.model_validate({"rating": 4})
        assert RatingGiving.model_validate(built.model_dump()) == built
        assert RatingGiving.model_validate_json(built.model_dump_json()) == built

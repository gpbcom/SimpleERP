from __future__ import annotations

import json
from datetime import UTC, datetime
from typing import Dict, Type

import pytest
from pydantic import JsonValue, ValidationError

from erp_models.base.opaque_id import OpaqueId
from erp_models.ids.company_id import CompanyId
from erp_models.ids.record_id import RecordId
from erp_models.records.request.exceptions import (
    SEInvalidRequestRatingException,
    SERequestRatingInvalidCompany,
    SERequestRatingInvalidRatedAt,
    SERequestRatingInvalidRating,
    SERequestRatingInvalidRequest,
)
from erp_models.records.request.rating import RequestRating


class TestRequestRating:
    RATED_AT = datetime(2026, 12, 6, 9, 30, tzinfo=UTC)

    def valid_fields(self) -> Dict[str, JsonValue]:
        return {"request": 17, "company": "acme", "rating": 4, "rated_at": "2026-12-06T09:30:00+00:00"}

    def test_defaults(self) -> None:
        rating = RequestRating.model_validate(self.valid_fields())
        assert rating.request == 17
        assert rating.company == CompanyId(value="acme")
        assert rating.rating == 4
        assert rating.rated_at == self.RATED_AT

    @pytest.mark.parametrize("bound", [RequestRating.RATING_MIN, RequestRating.RATING_MAX])
    def test_full_valid_construction(self, bound: int) -> None:
        rating = RequestRating(request=204, company="acme", rating=bound, rated_at=self.RATED_AT)
        assert rating.rating == bound

    @pytest.mark.parametrize(
        ("field", "error"),
        [
            ("request", SERequestRatingInvalidRequest),
            ("company", SERequestRatingInvalidCompany),
            ("rating", SERequestRatingInvalidRating),
            ("rated_at", SERequestRatingInvalidRatedAt),
        ],
    )
    def test_none_becomes_the_default(self, field: str, error: Type[Exception]) -> None:
        fields = self.valid_fields()
        fields[field] = None
        with pytest.raises(error):
            RequestRating.model_validate(fields)

    def test_a_company_is_stripped(self) -> None:
        fields = self.valid_fields()
        fields["company"] = "  acme "
        assert RequestRating.model_validate(fields).company == CompanyId(value="acme")

    @pytest.mark.parametrize(
        ("field", "value", "error"),
        [
            ("request", None, SERequestRatingInvalidRequest),
            ("request", 0, SERequestRatingInvalidRequest),
            ("request", True, SERequestRatingInvalidRequest),
            ("request", "17", SERequestRatingInvalidRequest),
            ("company", None, SERequestRatingInvalidCompany),
            ("company", "", SERequestRatingInvalidCompany),
            ("company", "   ", SERequestRatingInvalidCompany),
            ("company", 5, SERequestRatingInvalidCompany),
            ("rating", None, SERequestRatingInvalidRating),
            ("rating", 0, SERequestRatingInvalidRating),
            ("rating", 6, SERequestRatingInvalidRating),
            ("rating", -1, SERequestRatingInvalidRating),
            ("rating", True, SERequestRatingInvalidRating),
            ("rating", "4", SERequestRatingInvalidRating),
            ("rating", 3.5, SERequestRatingInvalidRating),
            ("rated_at", None, SERequestRatingInvalidRatedAt),
            ("rated_at", "", SERequestRatingInvalidRatedAt),
            ("rated_at", "yesterday", SERequestRatingInvalidRatedAt),
            ("rated_at", "2026-12-06T09:30:00", SERequestRatingInvalidRatedAt),
            ("rated_at", 5, SERequestRatingInvalidRatedAt),
            ("rated_at", True, SERequestRatingInvalidRatedAt),
        ],
    )
    def test_rejects_bad_values(self, field: str, value: JsonValue, error: Type[Exception]) -> None:
        fields = self.valid_fields()
        fields[field] = value
        with pytest.raises(error):
            RequestRating.model_validate(fields)

    @pytest.mark.parametrize("below", [True, False])
    def test_a_rating_outside_its_bounds_is_refused(self, below: bool) -> None:
        fields = self.valid_fields()
        fields["rating"] = RequestRating.RATING_MIN - 1 if below else RequestRating.RATING_MAX + 1
        with pytest.raises(SERequestRatingInvalidRating):
            RequestRating.model_validate(fields)

    def test_a_naive_datetime_is_refused(self) -> None:
        with pytest.raises(SERequestRatingInvalidRatedAt):
            RequestRating(request=1, company="acme", rating=3, rated_at=datetime(2026, 12, 6, 9, 30))

    @pytest.mark.parametrize("field", ["request", "company", "rating", "rated_at"])
    def test_a_missing_required_field_is_refused(self, field: str) -> None:
        fields = self.valid_fields()
        del fields[field]
        with pytest.raises(ValidationError):
            RequestRating.model_validate(fields)

    @pytest.mark.parametrize(
        "error",
        [
            SERequestRatingInvalidCompany,
            SERequestRatingInvalidRatedAt,
            SERequestRatingInvalidRating,
            SERequestRatingInvalidRequest,
        ],
    )
    def test_every_field_exception_shares_the_model_base(self, error: Type[Exception]) -> None:
        assert issubclass(error, SEInvalidRequestRatingException)
        assert issubclass(SEInvalidRequestRatingException, Exception)

    def test_the_model_is_frozen(self) -> None:
        rating = RequestRating.model_validate(self.valid_fields())
        with pytest.raises(ValidationError):
            rating.rating = 1

    def test_rejects_unknown_keys(self) -> None:
        fields = self.valid_fields()
        fields["internal_note"] = "hidden"
        with pytest.raises(ValidationError):
            RequestRating.model_validate(fields)

    def test_round_trip(self) -> None:
        rating = RequestRating(request=9, company="acme", rating=5, rated_at=self.RATED_AT)
        dumped = rating.model_dump(mode="json")
        assert dumped["rating"] == 5
        assert RequestRating.model_validate(dumped) == rating
        assert RequestRating.model_validate_json(rating.model_dump_json()) == rating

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
            built = RequestRating.model_validate({**self.valid_fields(), field: given})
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
        built = RequestRating.model_validate({**self.valid_fields(), field: text})
        assert built.model_dump()[field] == text
        assert built.model_dump(mode="json")[field] == text
        assert json.loads(built.model_dump_json())[field] == text
        assert RequestRating.model_validate_json(built.model_dump_json()) == built

    @pytest.mark.parametrize(
        ("field", "kind", "error"),
        [
            ("company", CompanyId, SERequestRatingInvalidCompany),
        ],
    )
    def test_an_id_of_another_kind_is_refused_with_the_field_exception(
        self, field: str, kind: Type[OpaqueId], error: Type[Exception]
    ) -> None:
        other = RecordId if kind is CompanyId else CompanyId
        with pytest.raises(error):
            RequestRating.model_validate({**self.valid_fields(), field: other(value=self.sample_ids()[field])})

    def sample_ids(self) -> Dict[str, str]:
        return {"company": "C-7"}

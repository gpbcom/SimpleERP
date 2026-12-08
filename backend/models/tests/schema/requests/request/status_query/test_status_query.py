from __future__ import annotations

from typing import Dict, Type

import pytest
from pydantic import JsonValue, ValidationError

from erp_models.schema.requests.request.status_query.exceptions import (
    SEInvalidRequestStatusQueryException,
    SERequestStatusQueryInvalidCompany,
    SERequestStatusQueryInvalidCursor,
    SERequestStatusQueryInvalidLimit,
)
from erp_models.schema.requests.request.status_query.status_query import RequestStatusQuery


class TestRequestStatusQuery:
    def valid_fields(self) -> Dict[str, JsonValue]:
        return {"company": "acme", "cursor": "bzI=", "limit": 20}

    def test_defaults(self) -> None:
        built = RequestStatusQuery.model_validate({"company": "acme"})
        assert built.company == "acme"
        assert built.cursor is None
        assert built.limit == 50

    def test_full_valid_construction(self) -> None:
        assert RequestStatusQuery.model_validate(self.valid_fields()).model_dump() == self.valid_fields()

    @pytest.mark.parametrize(("name", "default"), [("cursor", None), ("limit", 50)])
    def test_none_becomes_the_default(self, name: str, default: JsonValue) -> None:
        fields = self.valid_fields()
        fields[name] = None
        assert getattr(RequestStatusQuery.model_validate(fields), name) == default

    def test_the_bounds(self) -> None:
        assert RequestStatusQuery.LIMIT_MIN == 1
        assert RequestStatusQuery.LIMIT_MAX == 50

    @pytest.mark.parametrize("limit", [1, 25, 50])
    def test_a_limit_within_its_bounds_is_kept(self, limit: int) -> None:
        fields = self.valid_fields()
        fields["limit"] = limit
        assert RequestStatusQuery.model_validate(fields).limit == limit

    @pytest.mark.parametrize("limit", [0, -1, 51, 1000])
    def test_a_limit_outside_its_bounds_is_refused(self, limit: int) -> None:
        fields = self.valid_fields()
        fields["limit"] = limit
        with pytest.raises(SERequestStatusQueryInvalidLimit):
            RequestStatusQuery.model_validate(fields)

    @pytest.mark.parametrize(
        ("name", "value", "error"),
        [
            ("company", None, SERequestStatusQueryInvalidCompany),
            ("company", "", SERequestStatusQueryInvalidCompany),
            ("company", "  ", SERequestStatusQueryInvalidCompany),
            ("company", 5, SERequestStatusQueryInvalidCompany),
            ("cursor", "", SERequestStatusQueryInvalidCursor),
            ("cursor", " ", SERequestStatusQueryInvalidCursor),
            ("cursor", 5, SERequestStatusQueryInvalidCursor),
            ("cursor", True, SERequestStatusQueryInvalidCursor),
            ("limit", True, SERequestStatusQueryInvalidLimit),
            ("limit", "20", SERequestStatusQueryInvalidLimit),
            ("limit", 1.5, SERequestStatusQueryInvalidLimit),
        ],
    )
    def test_rejects_bad_values(self, name: str, value: JsonValue, error: Type[Exception]) -> None:
        fields = self.valid_fields()
        fields[name] = value
        with pytest.raises(error):
            RequestStatusQuery.model_validate(fields)

    def test_the_company_is_required(self) -> None:
        with pytest.raises(ValidationError):
            RequestStatusQuery.model_validate({"limit": 5})

    def test_a_text_is_stripped(self) -> None:
        built = RequestStatusQuery.model_validate({"company": " acme ", "cursor": " bzI= "})
        assert built.company == "acme"
        assert built.cursor == "bzI="

    def test_every_field_error_shares_the_base_exception(self) -> None:
        assert issubclass(SERequestStatusQueryInvalidLimit, SEInvalidRequestStatusQueryException)
        assert issubclass(SEInvalidRequestStatusQueryException, Exception)

    def test_rejects_unknown_keys(self) -> None:
        fields = self.valid_fields()
        fields["view"] = "all"
        with pytest.raises(ValidationError):
            RequestStatusQuery.model_validate(fields)

    def test_the_model_is_frozen(self) -> None:
        built = RequestStatusQuery.model_validate(self.valid_fields())
        with pytest.raises(ValidationError):
            built.limit = 10

    def test_round_trip(self) -> None:
        built = RequestStatusQuery.model_validate(self.valid_fields())
        assert RequestStatusQuery.model_validate(built.model_dump()) == built
        assert RequestStatusQuery.model_validate_json(built.model_dump_json()) == built

from __future__ import annotations

import json
from typing import Dict, Type

import pytest
from pydantic import JsonValue, ValidationError

from erp_models.base.opaque_id import OpaqueId
from erp_models.ids.company_id import CompanyId
from erp_models.ids.record_id import RecordId
from erp_models.schema.requests.request.status.exceptions import (
    SEInvalidRequestStatusQueryException,
    SERequestStatusQueryInvalidCompany,
    SERequestStatusQueryInvalidCursor,
    SERequestStatusQueryInvalidLimit,
    SERequestStatusQueryInvalidState,
    SERequestStatusQueryInvalidStatus,
    SERequestStatusQueryInvalidView,
)
from erp_models.schema.requests.request.status.query import RequestStatusQuery


class TestRequestStatusQuery:
    def valid_fields(self) -> Dict[str, JsonValue]:
        return {
            "company": "acme",
            "cursor": "bzI=",
            "limit": 20,
            "view": "open-counted",
            "state": "Active",
            "status": "shipped",
        }

    def test_defaults(self) -> None:
        built = RequestStatusQuery.model_validate({"company": "acme"})
        assert built.company == CompanyId(value="acme")
        assert built.cursor is None
        assert built.limit == 50
        assert built.view is None
        assert built.state is None
        assert built.status is None

    def test_full_valid_construction(self) -> None:
        assert RequestStatusQuery.model_validate(self.valid_fields()).model_dump() == self.valid_fields()

    @pytest.mark.parametrize(
        ("name", "default"), [("cursor", None), ("limit", 50), ("view", None), ("state", None), ("status", None)]
    )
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
            ("view", 5, SERequestStatusQueryInvalidView),
            ("view", True, SERequestStatusQueryInvalidView),
            ("state", 5, SERequestStatusQueryInvalidState),
            ("state", True, SERequestStatusQueryInvalidState),
            ("status", 5, SERequestStatusQueryInvalidStatus),
            ("status", True, SERequestStatusQueryInvalidStatus),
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
        assert built.company == CompanyId(value="acme")
        assert built.cursor == "bzI="

    def test_the_filters_are_the_state_and_status_that_were_sent_in_that_order(self) -> None:
        built = RequestStatusQuery.model_validate(self.valid_fields())
        assert list(built.filters.items()) == [("state", "Active"), ("status", "shipped")]

    @pytest.mark.parametrize(
        ("fields", "expected"),
        [
            ({"company": "acme"}, {}),
            ({"company": "acme", "state": "Active"}, {"state": "Active"}),
            ({"company": "acme", "status": "shipped"}, {"status": "shipped"}),
            ({"company": "acme", "view": "open-counted"}, {}),
        ],
    )
    def test_the_filters_leave_out_what_was_not_sent(
        self, fields: Dict[str, JsonValue], expected: Dict[str, str]
    ) -> None:
        assert RequestStatusQuery.model_validate(fields).filters == expected

    @pytest.mark.parametrize(
        "error",
        [SERequestStatusQueryInvalidState, SERequestStatusQueryInvalidStatus, SERequestStatusQueryInvalidView],
    )
    def test_the_new_field_errors_share_the_base_exception(self, error: Type[Exception]) -> None:
        assert issubclass(error, SEInvalidRequestStatusQueryException)

    def test_every_field_error_shares_the_base_exception(self) -> None:
        assert issubclass(SERequestStatusQueryInvalidLimit, SEInvalidRequestStatusQueryException)
        assert issubclass(SEInvalidRequestStatusQueryException, Exception)

    def test_rejects_unknown_keys(self) -> None:
        fields = self.valid_fields()
        fields["unknown"] = "x"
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
            built = RequestStatusQuery.model_validate({**self.valid_fields(), field: given})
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
        built = RequestStatusQuery.model_validate({**self.valid_fields(), field: text})
        assert built.model_dump()[field] == text
        assert built.model_dump(mode="json")[field] == text
        assert json.loads(built.model_dump_json())[field] == text
        assert RequestStatusQuery.model_validate_json(built.model_dump_json()) == built

    @pytest.mark.parametrize(
        ("field", "kind", "error"),
        [
            ("company", CompanyId, SERequestStatusQueryInvalidCompany),
        ],
    )
    def test_an_id_of_another_kind_is_refused_with_the_field_exception(
        self, field: str, kind: Type[OpaqueId], error: Type[Exception]
    ) -> None:
        other = RecordId if kind is CompanyId else CompanyId
        with pytest.raises(error):
            RequestStatusQuery.model_validate({**self.valid_fields(), field: other(value=self.sample_ids()[field])})

    def sample_ids(self) -> Dict[str, str]:
        return {"company": "C-7"}

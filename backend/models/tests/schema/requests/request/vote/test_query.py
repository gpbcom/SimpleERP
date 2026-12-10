from __future__ import annotations

import json
from typing import Dict, Type

import pytest
from pydantic import JsonValue, ValidationError

from erp_models.base.opaque_id import OpaqueId
from erp_models.ids.company_id import CompanyId
from erp_models.ids.record_id import RecordId
from erp_models.schema.requests.request.vote.exceptions import (
    SEInvalidRequestVoteQueryException,
    SERequestVoteQueryInvalidCompany,
    SERequestVoteQueryInvalidCursor,
    SERequestVoteQueryInvalidLimit,
    SERequestVoteQueryInvalidRequest,
    SERequestVoteQueryInvalidState,
    SERequestVoteQueryInvalidView,
    SERequestVoteQueryInvalidVoter,
)
from erp_models.schema.requests.request.vote.query import RequestVoteQuery


class TestRequestVoteQuery:
    def valid_fields(self) -> Dict[str, JsonValue]:
        return {
            "company": "acme",
            "cursor": "bzI=",
            "limit": 20,
            "view": "all",
            "state": "counted",
            "request": "17",
            "voter": "globex",
        }

    def test_defaults(self) -> None:
        built = RequestVoteQuery.model_validate({"company": "acme"})
        assert built.company == CompanyId(value="acme")
        assert built.cursor is None
        assert built.limit == RequestVoteQuery.LIMIT_MAX
        assert built.view is None
        assert built.state is None
        assert built.request is None
        assert built.voter is None

    def test_full_valid_construction(self) -> None:
        assert RequestVoteQuery.model_validate(self.valid_fields()).model_dump() == self.valid_fields()

    @pytest.mark.parametrize("name", ["cursor", "view", "state", "request", "voter"])
    def test_none_becomes_the_default(self, name: str) -> None:
        fields = self.valid_fields()
        fields[name] = None
        assert getattr(RequestVoteQuery.model_validate(fields), name) is None

    def test_a_none_limit_becomes_the_maximum(self) -> None:
        fields = self.valid_fields()
        fields["limit"] = None
        assert RequestVoteQuery.model_validate(fields).limit == RequestVoteQuery.LIMIT_MAX

    @pytest.mark.parametrize("limit", [RequestVoteQuery.LIMIT_MIN, 25, RequestVoteQuery.LIMIT_MAX])
    def test_a_limit_within_its_bounds_is_kept(self, limit: int) -> None:
        fields = self.valid_fields()
        fields["limit"] = limit
        assert RequestVoteQuery.model_validate(fields).limit == limit

    @pytest.mark.parametrize("below", [True, False])
    def test_a_limit_outside_its_bounds_is_refused(self, below: bool) -> None:
        fields = self.valid_fields()
        fields["limit"] = RequestVoteQuery.LIMIT_MIN - 1 if below else RequestVoteQuery.LIMIT_MAX + 1
        with pytest.raises(SERequestVoteQueryInvalidLimit):
            RequestVoteQuery.model_validate(fields)

    @pytest.mark.parametrize(
        ("name", "value", "error"),
        [
            ("company", None, SERequestVoteQueryInvalidCompany),
            ("company", "", SERequestVoteQueryInvalidCompany),
            ("company", "  ", SERequestVoteQueryInvalidCompany),
            ("company", 5, SERequestVoteQueryInvalidCompany),
            ("cursor", "", SERequestVoteQueryInvalidCursor),
            ("cursor", 5, SERequestVoteQueryInvalidCursor),
            ("cursor", True, SERequestVoteQueryInvalidCursor),
            ("limit", True, SERequestVoteQueryInvalidLimit),
            ("limit", "20", SERequestVoteQueryInvalidLimit),
            ("limit", 1.5, SERequestVoteQueryInvalidLimit),
            ("view", 5, SERequestVoteQueryInvalidView),
            ("view", True, SERequestVoteQueryInvalidView),
            ("state", 5, SERequestVoteQueryInvalidState),
            ("state", True, SERequestVoteQueryInvalidState),
            ("request", 5, SERequestVoteQueryInvalidRequest),
            ("request", True, SERequestVoteQueryInvalidRequest),
            ("voter", 5, SERequestVoteQueryInvalidVoter),
            ("voter", True, SERequestVoteQueryInvalidVoter),
        ],
    )
    def test_rejects_bad_values(self, name: str, value: JsonValue, error: Type[Exception]) -> None:
        fields = self.valid_fields()
        fields[name] = value
        with pytest.raises(error):
            RequestVoteQuery.model_validate(fields)

    def test_the_company_is_required(self) -> None:
        with pytest.raises(ValidationError):
            RequestVoteQuery.model_validate({"limit": 5})

    def test_the_filters_are_the_state_request_and_company_that_were_sent(self) -> None:
        built = RequestVoteQuery.model_validate(self.valid_fields())
        assert list(built.filters.items()) == [("state", "counted"), ("request", "17"), ("company", "globex")]

    def test_the_filters_leave_out_what_was_not_sent(self) -> None:
        assert RequestVoteQuery.model_validate({"company": "acme"}).filters == {}
        assert RequestVoteQuery.model_validate({"company": "acme", "voter": "globex"}).filters == {"company": "globex"}

    def test_every_field_error_shares_the_base_exception(self) -> None:
        assert issubclass(SERequestVoteQueryInvalidVoter, SEInvalidRequestVoteQueryException)
        assert issubclass(SEInvalidRequestVoteQueryException, Exception)

    def test_rejects_unknown_keys(self) -> None:
        fields = self.valid_fields()
        fields["unknown"] = "x"
        with pytest.raises(ValidationError):
            RequestVoteQuery.model_validate(fields)

    def test_the_model_is_frozen(self) -> None:
        built = RequestVoteQuery.model_validate(self.valid_fields())
        with pytest.raises(ValidationError):
            built.limit = 10

    def test_round_trip(self) -> None:
        built = RequestVoteQuery.model_validate(self.valid_fields())
        assert RequestVoteQuery.model_validate(built.model_dump()) == built
        assert RequestVoteQuery.model_validate_json(built.model_dump_json()) == built

    @pytest.mark.parametrize(
        ("field", "kind"),
        [
            ("company", CompanyId),
            ("voter", CompanyId),
        ],
    )
    def test_an_id_is_built_from_a_text_a_record_or_an_instance(self, field: str, kind: Type[OpaqueId]) -> None:
        text = self.sample_ids()[field]
        expected = kind(value=text)
        for given in (text, {"value": text}, expected):
            built = RequestVoteQuery.model_validate({**self.valid_fields(), field: given})
            assert getattr(built, field) == expected
            assert type(getattr(built, field)) is kind

    @pytest.mark.parametrize(
        ("field", "kind"),
        [
            ("company", CompanyId),
            ("voter", CompanyId),
        ],
    )
    def test_an_id_is_written_as_its_text(self, field: str, kind: Type[OpaqueId]) -> None:
        text = self.sample_ids()[field]
        built = RequestVoteQuery.model_validate({**self.valid_fields(), field: text})
        assert built.model_dump()[field] == text
        assert built.model_dump(mode="json")[field] == text
        assert json.loads(built.model_dump_json())[field] == text
        assert RequestVoteQuery.model_validate_json(built.model_dump_json()) == built

    @pytest.mark.parametrize(
        ("field", "kind", "error"),
        [
            ("company", CompanyId, SERequestVoteQueryInvalidCompany),
            ("voter", CompanyId, SERequestVoteQueryInvalidVoter),
        ],
    )
    def test_an_id_of_another_kind_is_refused_with_the_field_exception(
        self, field: str, kind: Type[OpaqueId], error: Type[Exception]
    ) -> None:
        other = RecordId if kind is CompanyId else CompanyId
        with pytest.raises(error):
            RequestVoteQuery.model_validate({**self.valid_fields(), field: other(value=self.sample_ids()[field])})

    @pytest.mark.parametrize(
        ("field", "kind"),
        [
            ("voter", CompanyId),
        ],
    )
    def test_an_absent_optional_id_stays_none(self, field: str, kind: Type[OpaqueId]) -> None:
        built = RequestVoteQuery.model_validate({**self.valid_fields(), field: None})
        assert getattr(built, field) is None

    def sample_ids(self) -> Dict[str, str]:
        return {"company": "C-7", "voter": "C-8"}

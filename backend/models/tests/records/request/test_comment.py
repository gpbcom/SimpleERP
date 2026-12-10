from __future__ import annotations

import json
from datetime import UTC, datetime
from typing import Dict, Type

import pytest
from pydantic import JsonValue, ValidationError

from erp_models.base.opaque_id import OpaqueId
from erp_models.ids.company_id import CompanyId
from erp_models.ids.record_id import RecordId
from erp_models.records.request.comment import RequestComment
from erp_models.records.request.exceptions import (
    SEInvalidRequestCommentException,
    SERequestCommentInvalidCompany,
    SERequestCommentInvalidCreatedAt,
    SERequestCommentInvalidRequest,
    SERequestCommentInvalidText,
)


class TestRequestComment:
    CREATED_AT = datetime(2026, 12, 6, 9, 30, tzinfo=UTC)

    def valid_fields(self) -> Dict[str, JsonValue]:
        return {"request": 17, "company": "acme", "text": "Please hurry.", "created_at": "2026-12-06T09:30:00+00:00"}

    def test_defaults(self) -> None:
        comment = RequestComment.model_validate(self.valid_fields())
        assert comment.request == 17
        assert comment.company == CompanyId(value="acme")
        assert comment.text == "Please hurry."
        assert comment.created_at == self.CREATED_AT

    def test_full_valid_construction(self) -> None:
        text = "x" * RequestComment.TEXT_MAX
        comment = RequestComment(request=204, company="acme", text=text, created_at=self.CREATED_AT)
        assert comment.request == 204
        assert comment.text == text

    @pytest.mark.parametrize(
        ("field", "error"),
        [
            ("request", SERequestCommentInvalidRequest),
            ("company", SERequestCommentInvalidCompany),
            ("text", SERequestCommentInvalidText),
            ("created_at", SERequestCommentInvalidCreatedAt),
        ],
    )
    def test_none_becomes_the_default(self, field: str, error: Type[Exception]) -> None:
        fields = self.valid_fields()
        fields[field] = None
        with pytest.raises(error):
            RequestComment.model_validate(fields)

    def test_a_text_and_a_company_are_stripped(self) -> None:
        fields = self.valid_fields()
        fields["text"] = "  hello \n"
        fields["company"] = " acme "
        comment = RequestComment.model_validate(fields)
        assert comment.text == "hello"
        assert comment.company == CompanyId(value="acme")

    @pytest.mark.parametrize(
        ("field", "value", "error"),
        [
            ("request", None, SERequestCommentInvalidRequest),
            ("request", 0, SERequestCommentInvalidRequest),
            ("request", True, SERequestCommentInvalidRequest),
            ("request", "17", SERequestCommentInvalidRequest),
            ("request", 1.5, SERequestCommentInvalidRequest),
            ("company", None, SERequestCommentInvalidCompany),
            ("company", "", SERequestCommentInvalidCompany),
            ("company", "   ", SERequestCommentInvalidCompany),
            ("company", 5, SERequestCommentInvalidCompany),
            ("text", None, SERequestCommentInvalidText),
            ("text", "", SERequestCommentInvalidText),
            ("text", "   ", SERequestCommentInvalidText),
            ("text", 5, SERequestCommentInvalidText),
            ("text", True, SERequestCommentInvalidText),
            ("created_at", None, SERequestCommentInvalidCreatedAt),
            ("created_at", "", SERequestCommentInvalidCreatedAt),
            ("created_at", "yesterday", SERequestCommentInvalidCreatedAt),
            ("created_at", "2026-12-06T09:30:00", SERequestCommentInvalidCreatedAt),
            ("created_at", 5, SERequestCommentInvalidCreatedAt),
            ("created_at", True, SERequestCommentInvalidCreatedAt),
        ],
    )
    def test_rejects_bad_values(self, field: str, value: JsonValue, error: Type[Exception]) -> None:
        fields = self.valid_fields()
        fields[field] = value
        with pytest.raises(error):
            RequestComment.model_validate(fields)

    def test_a_text_past_its_maximum_is_refused(self) -> None:
        fields = self.valid_fields()
        fields["text"] = "x" * (RequestComment.TEXT_MAX + 1)
        with pytest.raises(SERequestCommentInvalidText):
            RequestComment.model_validate(fields)

    def test_a_naive_datetime_is_refused(self) -> None:
        with pytest.raises(SERequestCommentInvalidCreatedAt):
            RequestComment(request=1, company="acme", text="hi", created_at=datetime(2026, 12, 6, 9, 30))

    @pytest.mark.parametrize("field", ["request", "company", "text", "created_at"])
    def test_a_missing_required_field_is_refused(self, field: str) -> None:
        fields = self.valid_fields()
        del fields[field]
        with pytest.raises(ValidationError):
            RequestComment.model_validate(fields)

    @pytest.mark.parametrize(
        "error",
        [
            SERequestCommentInvalidCompany,
            SERequestCommentInvalidCreatedAt,
            SERequestCommentInvalidRequest,
            SERequestCommentInvalidText,
        ],
    )
    def test_every_field_exception_shares_the_model_base(self, error: Type[Exception]) -> None:
        assert issubclass(error, SEInvalidRequestCommentException)
        assert issubclass(SEInvalidRequestCommentException, Exception)

    def test_the_model_is_frozen(self) -> None:
        comment = RequestComment.model_validate(self.valid_fields())
        with pytest.raises(ValidationError):
            comment.text = "other"

    def test_rejects_unknown_keys(self) -> None:
        fields = self.valid_fields()
        fields["internal_note"] = "hidden"
        with pytest.raises(ValidationError):
            RequestComment.model_validate(fields)

    def test_round_trip(self) -> None:
        comment = RequestComment(request=9, company="acme", text="Thanks", created_at=self.CREATED_AT)
        dumped = comment.model_dump(mode="json")
        assert dumped["text"] == "Thanks"
        assert RequestComment.model_validate(dumped) == comment
        assert RequestComment.model_validate_json(comment.model_dump_json()) == comment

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
            built = RequestComment.model_validate({**self.valid_fields(), field: given})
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
        built = RequestComment.model_validate({**self.valid_fields(), field: text})
        assert built.model_dump()[field] == text
        assert built.model_dump(mode="json")[field] == text
        assert json.loads(built.model_dump_json())[field] == text
        assert RequestComment.model_validate_json(built.model_dump_json()) == built

    @pytest.mark.parametrize(
        ("field", "kind", "error"),
        [
            ("company", CompanyId, SERequestCommentInvalidCompany),
        ],
    )
    def test_an_id_of_another_kind_is_refused_with_the_field_exception(
        self, field: str, kind: Type[OpaqueId], error: Type[Exception]
    ) -> None:
        other = RecordId if kind is CompanyId else CompanyId
        with pytest.raises(error):
            RequestComment.model_validate({**self.valid_fields(), field: other(value=self.sample_ids()[field])})

    def sample_ids(self) -> Dict[str, str]:
        return {"company": "C-7"}

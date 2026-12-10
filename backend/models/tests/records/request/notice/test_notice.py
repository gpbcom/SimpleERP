from __future__ import annotations

import json
from datetime import UTC, datetime
from typing import Dict, Type

import pytest
from pydantic import JsonValue, ValidationError

from erp_models.base.opaque_id import OpaqueId
from erp_models.ids.company_id import CompanyId
from erp_models.ids.record_id import RecordId
from erp_models.records.request.enums import RequestState
from erp_models.records.request.notice.enums import NoticeChannel, NoticeKind
from erp_models.records.request.notice.exceptions import (
    SEInvalidRequestNoticeException,
    SERequestNoticeInvalidAiDisclosed,
    SERequestNoticeInvalidChannel,
    SERequestNoticeInvalidCompany,
    SERequestNoticeInvalidCreatedAt,
    SERequestNoticeInvalidFactoryLink,
    SERequestNoticeInvalidKind,
    SERequestNoticeInvalidReason,
    SERequestNoticeInvalidRelease,
    SERequestNoticeInvalidReporter,
    SERequestNoticeInvalidRequest,
    SERequestNoticeInvalidStatus,
    SERequestNoticeInvalidText,
)
from erp_models.records.request.notice.notice import RequestNotice


class TestRequestNotice:
    CREATED_AT = datetime(2026, 12, 6, 9, 30, tzinfo=UTC)

    def valid_fields(self) -> Dict[str, JsonValue]:
        return {
            "request": 17,
            "company": "acme",
            "channel": "app",
            "kind": "status-changed",
            "status": "studied",
            "text": "We looked at your request. This text was written by an AI.",
            "created_at": "2026-12-06T09:30:00+00:00",
        }

    def test_defaults(self) -> None:
        notice = RequestNotice.model_validate(self.valid_fields())
        assert notice.request == 17
        assert notice.company == CompanyId(value="acme")
        assert notice.reporter is None
        assert notice.channel is NoticeChannel.APP
        assert notice.kind is NoticeKind.STATUS_CHANGED
        assert notice.status is RequestState.STUDIED
        assert notice.release is None
        assert notice.reason is None
        assert notice.ai_disclosed is True
        assert notice.factory_link is None
        assert notice.created_at == self.CREATED_AT

    def test_class_bounds(self) -> None:
        assert RequestNotice.REQUEST_MIN == 1
        assert RequestNotice.TEXT_LENGTH_MAX == 2000

    def test_full_valid_construction(self) -> None:
        notice = RequestNotice(
            request=204,
            company="acme",
            reporter="ada",
            channel=NoticeChannel.EMAIL,
            kind=NoticeKind.SHIPPED,
            status=RequestState.SHIPPED,
            release="3.4.0",
            reason="Done.",
            text="Shipped in 3.4.0.",
            ai_disclosed=False,
            factory_link="https://factory.example.com/r/204",
            created_at=self.CREATED_AT,
        )
        assert notice.reporter == "ada"
        assert notice.channel is NoticeChannel.EMAIL
        assert notice.kind is NoticeKind.SHIPPED
        assert notice.release == "3.4.0"
        assert notice.ai_disclosed is False
        assert notice.factory_link == "https://factory.example.com/r/204"

    @pytest.mark.parametrize("field", ["reporter", "release", "reason", "factory_link"])
    def test_none_becomes_the_default(self, field: str) -> None:
        fields = self.valid_fields()
        fields[field] = None
        assert getattr(RequestNotice.model_validate(fields), field) is None

    def test_none_ai_disclosed_becomes_true(self) -> None:
        fields = self.valid_fields()
        fields["ai_disclosed"] = None
        assert RequestNotice.model_validate(fields).ai_disclosed is True

    @pytest.mark.parametrize(
        ("field", "value", "expected"),
        [
            ("company", " acme ", "acme"),
            ("reporter", " ada ", "ada"),
            ("release", " 1.2.3 ", "1.2.3"),
            ("text", "  Hello.  ", "Hello."),
        ],
    )
    def test_strings_are_stripped(self, field: str, value: str, expected: str) -> None:
        fields = self.valid_fields()
        fields[field] = value
        assert str(getattr(RequestNotice.model_validate(fields), field)) == expected

    @pytest.mark.parametrize("field", ["request", "company", "channel", "kind", "status", "text", "created_at"])
    def test_a_missing_required_field_is_refused(self, field: str) -> None:
        fields = self.valid_fields()
        del fields[field]
        with pytest.raises(ValidationError):
            RequestNotice.model_validate(fields)

    @pytest.mark.parametrize(
        ("field", "value", "error"),
        [
            ("request", None, SERequestNoticeInvalidRequest),
            ("request", 0, SERequestNoticeInvalidRequest),
            ("request", True, SERequestNoticeInvalidRequest),
            ("request", "17", SERequestNoticeInvalidRequest),
            ("company", None, SERequestNoticeInvalidCompany),
            ("company", "", SERequestNoticeInvalidCompany),
            ("company", "  ", SERequestNoticeInvalidCompany),
            ("company", 5, SERequestNoticeInvalidCompany),
            ("reporter", "", SERequestNoticeInvalidReporter),
            ("reporter", "  ", SERequestNoticeInvalidReporter),
            ("reporter", 5, SERequestNoticeInvalidReporter),
            ("channel", None, SERequestNoticeInvalidChannel),
            ("channel", "sms", SERequestNoticeInvalidChannel),
            ("channel", "", SERequestNoticeInvalidChannel),
            ("channel", True, SERequestNoticeInvalidChannel),
            ("kind", None, SERequestNoticeInvalidKind),
            ("kind", "status_changed", SERequestNoticeInvalidKind),
            ("kind", "", SERequestNoticeInvalidKind),
            ("kind", 3, SERequestNoticeInvalidKind),
            ("status", None, SERequestNoticeInvalidStatus),
            ("status", "closed", SERequestNoticeInvalidStatus),
            ("status", "", SERequestNoticeInvalidStatus),
            ("release", "", SERequestNoticeInvalidRelease),
            ("release", "3.4", SERequestNoticeInvalidRelease),
            ("release", "v3.4.0", SERequestNoticeInvalidRelease),
            ("release", 340, SERequestNoticeInvalidRelease),
            ("reason", "", SERequestNoticeInvalidReason),
            ("reason", "  ", SERequestNoticeInvalidReason),
            ("reason", 5, SERequestNoticeInvalidReason),
            ("text", None, SERequestNoticeInvalidText),
            ("text", "", SERequestNoticeInvalidText),
            ("text", "   ", SERequestNoticeInvalidText),
            ("text", "x" * 2001, SERequestNoticeInvalidText),
            ("text", 5, SERequestNoticeInvalidText),
            ("ai_disclosed", "yes", SERequestNoticeInvalidAiDisclosed),
            ("ai_disclosed", 1, SERequestNoticeInvalidAiDisclosed),
            ("ai_disclosed", 0, SERequestNoticeInvalidAiDisclosed),
            ("factory_link", "", SERequestNoticeInvalidFactoryLink),
            ("factory_link", "  ", SERequestNoticeInvalidFactoryLink),
            ("factory_link", 5, SERequestNoticeInvalidFactoryLink),
            ("created_at", None, SERequestNoticeInvalidCreatedAt),
            ("created_at", "", SERequestNoticeInvalidCreatedAt),
            ("created_at", "yesterday", SERequestNoticeInvalidCreatedAt),
            ("created_at", "2026-12-06T09:30:00", SERequestNoticeInvalidCreatedAt),
            ("created_at", 5, SERequestNoticeInvalidCreatedAt),
        ],
    )
    def test_rejects_bad_values(self, field: str, value: JsonValue, error: Type[Exception]) -> None:
        fields = self.valid_fields()
        fields[field] = value
        with pytest.raises(error):
            RequestNotice.model_validate(fields)

    def test_a_naive_datetime_is_refused(self) -> None:
        with pytest.raises(SERequestNoticeInvalidCreatedAt):
            RequestNotice(
                request=1,
                company="acme",
                channel=NoticeChannel.APP,
                kind=NoticeKind.STATUS_CHANGED,
                status=RequestState.STUDIED,
                text="Hello.",
                created_at=datetime(2026, 12, 6, 9, 30),
            )

    def test_the_longest_text_is_accepted(self) -> None:
        fields = self.valid_fields()
        fields["text"] = "x" * 2000
        assert len(RequestNotice.model_validate(fields).text) == 2000

    def test_every_field_exception_shares_the_model_base(self) -> None:
        assert issubclass(SERequestNoticeInvalidText, SEInvalidRequestNoticeException)
        assert not issubclass(SEInvalidRequestNoticeException, ValueError)

    def test_the_model_is_frozen(self) -> None:
        notice = RequestNotice.model_validate(self.valid_fields())
        with pytest.raises(ValidationError):
            notice.text = "changed"

    def test_rejects_unknown_keys(self) -> None:
        fields = self.valid_fields()
        fields["internal_note"] = "hidden"
        with pytest.raises(ValidationError):
            RequestNotice.model_validate(fields)

    def test_round_trip(self) -> None:
        notice = RequestNotice(
            request=9,
            company="acme",
            reporter="ada",
            channel=NoticeChannel.EMAIL,
            kind=NoticeKind.FACTORY_OFFER,
            status=RequestState.PLANNED,
            release="1.0.2",
            reason="Soon.",
            text="Planned.",
            factory_link="https://factory.example.com/r/9",
            created_at=self.CREATED_AT,
        )
        dumped = notice.model_dump(mode="json")
        assert dumped["channel"] == "email"
        assert dumped["kind"] == "factory-offer"
        assert dumped["status"] == "planned"
        assert RequestNotice.model_validate(dumped) == notice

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
            built = RequestNotice.model_validate({**self.valid_fields(), field: given})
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
        built = RequestNotice.model_validate({**self.valid_fields(), field: text})
        assert built.model_dump()[field] == text
        assert built.model_dump(mode="json")[field] == text
        assert json.loads(built.model_dump_json())[field] == text
        assert RequestNotice.model_validate_json(built.model_dump_json()) == built

    @pytest.mark.parametrize(
        ("field", "kind", "error"),
        [
            ("company", CompanyId, SERequestNoticeInvalidCompany),
        ],
    )
    def test_an_id_of_another_kind_is_refused_with_the_field_exception(
        self, field: str, kind: Type[OpaqueId], error: Type[Exception]
    ) -> None:
        other = RecordId if kind is CompanyId else CompanyId
        with pytest.raises(error):
            RequestNotice.model_validate({**self.valid_fields(), field: other(value=self.sample_ids()[field])})

    def sample_ids(self) -> Dict[str, str]:
        return {"company": "C-7"}

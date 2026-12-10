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
from erp_models.records.request.webhook.enums import WebhookEvent
from erp_models.records.request.webhook.exceptions import (
    SEInvalidRequestWebhookException,
    SERequestWebhookInvalidCompany,
    SERequestWebhookInvalidEvent,
    SERequestWebhookInvalidOccurredAt,
    SERequestWebhookInvalidReason,
    SERequestWebhookInvalidRelease,
    SERequestWebhookInvalidRequest,
    SERequestWebhookInvalidStatus,
)
from erp_models.records.request.webhook.webhook import RequestWebhook


class TestRequestWebhook:
    OCCURRED_AT = datetime(2026, 12, 6, 9, 30, tzinfo=UTC)

    def valid_fields(self) -> Dict[str, JsonValue]:
        return {
            "request": 17,
            "company": "acme",
            "status": "studied",
            "occurred_at": "2026-12-06T09:30:00+00:00",
        }

    def test_defaults(self) -> None:
        webhook = RequestWebhook.model_validate(self.valid_fields())
        assert webhook.event is WebhookEvent.REQUEST_STATUS_CHANGED
        assert webhook.request == 17
        assert webhook.company == CompanyId(value="acme")
        assert webhook.status is RequestState.STUDIED
        assert webhook.release is None
        assert webhook.reason is None
        assert webhook.occurred_at == self.OCCURRED_AT

    def test_the_request_bound_is_one(self) -> None:
        assert RequestWebhook.REQUEST_MIN == 1

    def test_full_valid_construction(self) -> None:
        webhook = RequestWebhook(
            event=WebhookEvent.REQUEST_STATUS_CHANGED,
            request=204,
            company="acme",
            status=RequestState.SHIPPED,
            release="3.4.0",
            reason="Done.",
            occurred_at=self.OCCURRED_AT,
        )
        assert webhook.request == 204
        assert webhook.status is RequestState.SHIPPED
        assert webhook.release == "3.4.0"
        assert webhook.reason == "Done."

    @pytest.mark.parametrize("field", ["event", "release", "reason"])
    def test_none_becomes_the_default(self, field: str) -> None:
        fields = self.valid_fields()
        fields[field] = None
        webhook = RequestWebhook.model_validate(fields)
        expected = WebhookEvent.REQUEST_STATUS_CHANGED if field == "event" else None
        assert getattr(webhook, field) == expected

    @pytest.mark.parametrize(
        ("field", "value", "expected"),
        [
            ("company", " acme ", "acme"),
            ("release", " 1.2.3 ", "1.2.3"),
            ("reason", "  Soon. ", "Soon."),
        ],
    )
    def test_strings_are_stripped(self, field: str, value: str, expected: str) -> None:
        fields = self.valid_fields()
        fields[field] = value
        assert str(getattr(RequestWebhook.model_validate(fields), field)) == expected

    @pytest.mark.parametrize("field", ["request", "company", "status", "occurred_at"])
    def test_a_missing_required_field_is_refused(self, field: str) -> None:
        fields = self.valid_fields()
        del fields[field]
        with pytest.raises(ValidationError):
            RequestWebhook.model_validate(fields)

    @pytest.mark.parametrize(
        ("field", "value", "error"),
        [
            ("event", "request_status_changed", SERequestWebhookInvalidEvent),
            ("event", "", SERequestWebhookInvalidEvent),
            ("event", 3, SERequestWebhookInvalidEvent),
            ("event", True, SERequestWebhookInvalidEvent),
            ("request", None, SERequestWebhookInvalidRequest),
            ("request", 0, SERequestWebhookInvalidRequest),
            ("request", True, SERequestWebhookInvalidRequest),
            ("request", "17", SERequestWebhookInvalidRequest),
            ("company", None, SERequestWebhookInvalidCompany),
            ("company", "", SERequestWebhookInvalidCompany),
            ("company", "   ", SERequestWebhookInvalidCompany),
            ("company", 5, SERequestWebhookInvalidCompany),
            ("status", None, SERequestWebhookInvalidStatus),
            ("status", "closed", SERequestWebhookInvalidStatus),
            ("status", "", SERequestWebhookInvalidStatus),
            ("status", 2, SERequestWebhookInvalidStatus),
            ("release", "", SERequestWebhookInvalidRelease),
            ("release", "3.4", SERequestWebhookInvalidRelease),
            ("release", "v3.4.0", SERequestWebhookInvalidRelease),
            ("release", 340, SERequestWebhookInvalidRelease),
            ("reason", "", SERequestWebhookInvalidReason),
            ("reason", "   ", SERequestWebhookInvalidReason),
            ("reason", 5, SERequestWebhookInvalidReason),
            ("occurred_at", None, SERequestWebhookInvalidOccurredAt),
            ("occurred_at", "", SERequestWebhookInvalidOccurredAt),
            ("occurred_at", "yesterday", SERequestWebhookInvalidOccurredAt),
            ("occurred_at", "2026-12-06T09:30:00", SERequestWebhookInvalidOccurredAt),
            ("occurred_at", 5, SERequestWebhookInvalidOccurredAt),
            ("occurred_at", True, SERequestWebhookInvalidOccurredAt),
        ],
    )
    def test_rejects_bad_values(self, field: str, value: JsonValue, error: Type[Exception]) -> None:
        fields = self.valid_fields()
        fields[field] = value
        with pytest.raises(error):
            RequestWebhook.model_validate(fields)

    def test_a_naive_datetime_is_refused(self) -> None:
        with pytest.raises(SERequestWebhookInvalidOccurredAt):
            RequestWebhook(
                request=1,
                company="acme",
                status=RequestState.STUDIED,
                occurred_at=datetime(2026, 12, 6, 9, 30),
            )

    @pytest.mark.parametrize(
        "error",
        [
            SERequestWebhookInvalidCompany,
            SERequestWebhookInvalidEvent,
            SERequestWebhookInvalidOccurredAt,
            SERequestWebhookInvalidReason,
            SERequestWebhookInvalidRelease,
            SERequestWebhookInvalidRequest,
            SERequestWebhookInvalidStatus,
        ],
    )
    def test_every_field_exception_shares_the_model_base(self, error: Type[Exception]) -> None:
        assert issubclass(error, SEInvalidRequestWebhookException)

    def test_the_model_base_is_not_a_value_error(self) -> None:
        assert not issubclass(SEInvalidRequestWebhookException, ValueError)

    def test_the_model_is_frozen(self) -> None:
        webhook = RequestWebhook.model_validate(self.valid_fields())
        with pytest.raises(ValidationError):
            webhook.company = "other"

    def test_rejects_unknown_keys(self) -> None:
        fields = self.valid_fields()
        fields["internal_note"] = "hidden"
        with pytest.raises(ValidationError):
            RequestWebhook.model_validate(fields)

    def test_round_trip(self) -> None:
        webhook = RequestWebhook(
            request=9,
            company="acme",
            status=RequestState.PLANNED,
            release="1.0.2",
            reason="Soon.",
            occurred_at=self.OCCURRED_AT,
        )
        dumped = webhook.model_dump(mode="json")
        assert dumped["event"] == "request-status-changed"
        assert dumped["status"] == "planned"
        assert RequestWebhook.model_validate(dumped) == webhook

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
            built = RequestWebhook.model_validate({**self.valid_fields(), field: given})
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
        built = RequestWebhook.model_validate({**self.valid_fields(), field: text})
        assert built.model_dump()[field] == text
        assert built.model_dump(mode="json")[field] == text
        assert json.loads(built.model_dump_json())[field] == text
        assert RequestWebhook.model_validate_json(built.model_dump_json()) == built

    @pytest.mark.parametrize(
        ("field", "kind", "error"),
        [
            ("company", CompanyId, SERequestWebhookInvalidCompany),
        ],
    )
    def test_an_id_of_another_kind_is_refused_with_the_field_exception(
        self, field: str, kind: Type[OpaqueId], error: Type[Exception]
    ) -> None:
        other = RecordId if kind is CompanyId else CompanyId
        with pytest.raises(error):
            RequestWebhook.model_validate({**self.valid_fields(), field: other(value=self.sample_ids()[field])})

    def sample_ids(self) -> Dict[str, str]:
        return {"company": "C-7"}

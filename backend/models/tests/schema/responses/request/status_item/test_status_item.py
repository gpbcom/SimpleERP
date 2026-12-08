from __future__ import annotations

from datetime import UTC, datetime
from typing import Dict, Type

import pytest
from pydantic import JsonValue, ValidationError

from erp_models.records.request.enums import RequestKind, RequestState
from erp_models.schema.responses.request.status_item.exceptions import (
    SEInvalidRequestStatusItemException,
    SERequestStatusItemInvalidChangedAt,
    SERequestStatusItemInvalidKind,
    SERequestStatusItemInvalidReason,
    SERequestStatusItemInvalidReference,
    SERequestStatusItemInvalidRelease,
    SERequestStatusItemInvalidRequest,
    SERequestStatusItemInvalidStatus,
)
from erp_models.schema.responses.request.status_item.status_item import RequestStatusItem


class TestRequestStatusItem:
    def valid_fields(self) -> Dict[str, JsonValue]:
        return {
            "reference": "sub-0001",
            "request": 12,
            "kind": "feature",
            "status": "shipped",
            "release": "3.4.0",
            "reason": "Shipped as asked.",
            "changed_at": "2026-12-01T09:30:00+00:00",
        }

    def minimal_fields(self) -> Dict[str, JsonValue]:
        return {"reference": "sub-0001", "kind": "bug", "status": "received"}

    def test_defaults(self) -> None:
        built = RequestStatusItem.model_validate(self.minimal_fields())
        assert built.reference == "sub-0001"
        assert built.request is None
        assert built.kind is RequestKind.BUG
        assert built.status is RequestState.RECEIVED
        assert built.release is None
        assert built.reason is None
        assert built.changed_at is None
        assert RequestStatusItem.REQUEST_MIN == 1

    def test_full_valid_construction(self) -> None:
        built = RequestStatusItem.model_validate(self.valid_fields())
        assert built.request == 12
        assert built.kind is RequestKind.FEATURE
        assert built.status is RequestState.SHIPPED
        assert built.release == "3.4.0"
        assert built.reason == "Shipped as asked."
        assert built.changed_at == datetime(2026, 12, 1, 9, 30, tzinfo=UTC)

    @pytest.mark.parametrize("name", ["request", "release", "reason", "changed_at"])
    def test_none_becomes_the_default(self, name: str) -> None:
        fields = self.valid_fields()
        fields[name] = None
        assert getattr(RequestStatusItem.model_validate(fields), name) is None

    def test_an_enum_member_is_accepted(self) -> None:
        built = RequestStatusItem.model_validate(
            {**self.valid_fields(), "kind": RequestKind.BUG, "status": RequestState.STUDIED}
        )
        assert built.kind is RequestKind.BUG
        assert built.status is RequestState.STUDIED

    @pytest.mark.parametrize(
        ("name", "value", "error"),
        [
            ("reference", None, SERequestStatusItemInvalidReference),
            ("reference", "", SERequestStatusItemInvalidReference),
            ("reference", "  ", SERequestStatusItemInvalidReference),
            ("reference", 5, SERequestStatusItemInvalidReference),
            ("request", 0, SERequestStatusItemInvalidRequest),
            ("request", True, SERequestStatusItemInvalidRequest),
            ("request", "12", SERequestStatusItemInvalidRequest),
            ("kind", "question", SERequestStatusItemInvalidKind),
            ("kind", None, SERequestStatusItemInvalidKind),
            ("kind", 5, SERequestStatusItemInvalidKind),
            ("status", "closed", SERequestStatusItemInvalidStatus),
            ("status", None, SERequestStatusItemInvalidStatus),
            ("status", True, SERequestStatusItemInvalidStatus),
            ("release", "3.4", SERequestStatusItemInvalidRelease),
            ("release", "v3.4.0", SERequestStatusItemInvalidRelease),
            ("release", 5, SERequestStatusItemInvalidRelease),
            ("reason", "", SERequestStatusItemInvalidReason),
            ("reason", " ", SERequestStatusItemInvalidReason),
            ("reason", 5, SERequestStatusItemInvalidReason),
            ("changed_at", "2026-12-01T09:30:00", SERequestStatusItemInvalidChangedAt),
            ("changed_at", "yesterday", SERequestStatusItemInvalidChangedAt),
            ("changed_at", datetime(2026, 12, 1, 9, 30), SERequestStatusItemInvalidChangedAt),
            ("changed_at", 5, SERequestStatusItemInvalidChangedAt),
        ],
    )
    def test_rejects_bad_values(self, name: str, value: JsonValue, error: Type[Exception]) -> None:
        fields = self.valid_fields()
        fields[name] = value
        with pytest.raises(error):
            RequestStatusItem.model_validate(fields)

    @pytest.mark.parametrize("name", ["reference", "kind", "status"])
    def test_a_missing_field_is_refused(self, name: str) -> None:
        fields = self.valid_fields()
        del fields[name]
        with pytest.raises(ValidationError):
            RequestStatusItem.model_validate(fields)

    def test_every_field_error_shares_the_base_exception(self) -> None:
        assert issubclass(SERequestStatusItemInvalidStatus, SEInvalidRequestStatusItemException)
        assert issubclass(SEInvalidRequestStatusItemException, Exception)

    def test_rejects_unknown_keys(self) -> None:
        fields = self.valid_fields()
        fields["company"] = "acme"
        with pytest.raises(ValidationError):
            RequestStatusItem.model_validate(fields)

    def test_the_model_is_frozen(self) -> None:
        built = RequestStatusItem.model_validate(self.valid_fields())
        with pytest.raises(ValidationError):
            built.request = 13

    def test_round_trip(self) -> None:
        built = RequestStatusItem.model_validate(self.valid_fields())
        assert RequestStatusItem.model_validate(built.model_dump()) == built
        assert RequestStatusItem.model_validate_json(built.model_dump_json()) == built

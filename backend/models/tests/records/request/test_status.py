from __future__ import annotations

from datetime import UTC, datetime
from typing import Dict, Type

import pytest
from pydantic import JsonValue, ValidationError

from erp_models.records.request.enums import RequestState
from erp_models.records.request.exceptions import (
    SEInvalidRequestStatusException,
    SERequestStatusDeclinedWithoutReason,
    SERequestStatusInvalidChangedAt,
    SERequestStatusInvalidReason,
    SERequestStatusInvalidRelease,
    SERequestStatusInvalidRequest,
    SERequestStatusInvalidStatus,
    SERequestStatusInvalidTitle,
    SERequestStatusPlannedWithoutRelease,
    SERequestStatusShippedWithoutRelease,
)
from erp_models.records.request.status import RequestStatus


class TestRequestStatus:
    CHANGED_AT = datetime(2026, 12, 6, 9, 30, tzinfo=UTC)

    def valid_fields(self) -> Dict[str, JsonValue]:
        return {"request": 17, "status": "studied", "changed_at": "2026-12-06T09:30:00+00:00"}

    def test_defaults(self) -> None:
        status = RequestStatus.model_validate(self.valid_fields())
        assert status.request == 17
        assert status.status == RequestState.STUDIED
        assert status.release is None
        assert status.reason is None
        assert status.title is None
        assert status.changed_at == self.CHANGED_AT

    def test_class_bounds(self) -> None:
        assert RequestStatus.REQUEST_MIN == 1
        assert RequestStatus.REASON_LENGTH_MAX == 500
        assert RequestStatus.TITLE_LENGTH_MAX == 200

    def test_full_valid_construction(self) -> None:
        status = RequestStatus(
            request=204,
            status=RequestState.SHIPPED,
            release="3.4.0",
            reason="Done.",
            title="Export the invoices",
            changed_at=self.CHANGED_AT,
        )
        assert status.request == 204
        assert status.status is RequestState.SHIPPED
        assert status.release == "3.4.0"
        assert status.reason == "Done."
        assert status.title == "Export the invoices"

    @pytest.mark.parametrize("field", ["release", "reason", "title"])
    def test_none_becomes_the_default(self, field: str) -> None:
        fields = self.valid_fields()
        fields[field] = None
        assert getattr(RequestStatus.model_validate(fields), field) is None

    @pytest.mark.parametrize(
        ("field", "value", "expected"),
        [
            ("release", "  10.20.30 ", "10.20.30"),
            ("reason", "  Too big. ", "Too big."),
            ("title", "  A title ", "A title"),
        ],
    )
    def test_strings_are_stripped(self, field: str, value: str, expected: str) -> None:
        fields = self.valid_fields()
        fields[field] = value
        assert getattr(RequestStatus.model_validate(fields), field) == expected

    def test_a_text_date_with_an_offset_is_accepted(self) -> None:
        fields = self.valid_fields()
        fields["changed_at"] = "2026-12-06T10:30:00+01:00"
        assert RequestStatus.model_validate(fields).changed_at == self.CHANGED_AT

    @pytest.mark.parametrize("state", ["received", "studied"])
    def test_a_status_needing_nothing_else_is_accepted(self, state: str) -> None:
        fields = self.valid_fields()
        fields["status"] = state
        assert RequestStatus.model_validate(fields).release is None

    @pytest.mark.parametrize("field", ["request", "status", "changed_at"])
    def test_a_missing_required_field_is_refused(self, field: str) -> None:
        fields = self.valid_fields()
        del fields[field]
        with pytest.raises(ValidationError):
            RequestStatus.model_validate(fields)

    @pytest.mark.parametrize(
        ("field", "value", "error"),
        [
            ("request", None, SERequestStatusInvalidRequest),
            ("request", 0, SERequestStatusInvalidRequest),
            ("request", -3, SERequestStatusInvalidRequest),
            ("request", True, SERequestStatusInvalidRequest),
            ("request", False, SERequestStatusInvalidRequest),
            ("request", "17", SERequestStatusInvalidRequest),
            ("request", 1.5, SERequestStatusInvalidRequest),
            ("status", None, SERequestStatusInvalidStatus),
            ("status", "", SERequestStatusInvalidStatus),
            ("status", "closed", SERequestStatusInvalidStatus),
            ("status", 2, SERequestStatusInvalidStatus),
            ("status", True, SERequestStatusInvalidStatus),
            ("release", "", SERequestStatusInvalidRelease),
            ("release", "   ", SERequestStatusInvalidRelease),
            ("release", "3.4", SERequestStatusInvalidRelease),
            ("release", "3.4.0.1", SERequestStatusInvalidRelease),
            ("release", "v3.4.0", SERequestStatusInvalidRelease),
            ("release", "3.4.x", SERequestStatusInvalidRelease),
            ("release", "3.4.0-rc1", SERequestStatusInvalidRelease),
            ("release", 340, SERequestStatusInvalidRelease),
            ("release", True, SERequestStatusInvalidRelease),
            ("reason", "", SERequestStatusInvalidReason),
            ("reason", "   ", SERequestStatusInvalidReason),
            ("reason", "x" * 501, SERequestStatusInvalidReason),
            ("reason", 5, SERequestStatusInvalidReason),
            ("reason", True, SERequestStatusInvalidReason),
            ("title", "", SERequestStatusInvalidTitle),
            ("title", "   ", SERequestStatusInvalidTitle),
            ("title", "x" * 201, SERequestStatusInvalidTitle),
            ("title", 5, SERequestStatusInvalidTitle),
            ("title", False, SERequestStatusInvalidTitle),
            ("changed_at", None, SERequestStatusInvalidChangedAt),
            ("changed_at", "", SERequestStatusInvalidChangedAt),
            ("changed_at", "yesterday", SERequestStatusInvalidChangedAt),
            ("changed_at", "2026-12-06T09:30:00", SERequestStatusInvalidChangedAt),
            ("changed_at", 5, SERequestStatusInvalidChangedAt),
            ("changed_at", True, SERequestStatusInvalidChangedAt),
        ],
    )
    def test_rejects_bad_values(self, field: str, value: JsonValue, error: Type[Exception]) -> None:
        fields = self.valid_fields()
        fields[field] = value
        with pytest.raises(error):
            RequestStatus.model_validate(fields)

    def test_a_naive_datetime_is_refused(self) -> None:
        with pytest.raises(SERequestStatusInvalidChangedAt):
            RequestStatus(request=1, status=RequestState.STUDIED, changed_at=datetime(2026, 12, 6, 9, 30))

    def test_the_longest_reason_and_title_are_accepted(self) -> None:
        fields = self.valid_fields()
        fields["reason"] = "x" * 500
        fields["title"] = "y" * 200
        status = RequestStatus.model_validate(fields)
        assert len(status.reason or "") == 500
        assert len(status.title or "") == 200

    @pytest.mark.parametrize("extra", [{}, {"release": None}])
    def test_shipped_without_a_release_is_refused(self, extra: Dict[str, JsonValue]) -> None:
        fields = self.valid_fields()
        fields["status"] = "shipped"
        fields.update(extra)
        with pytest.raises(SERequestStatusShippedWithoutRelease):
            RequestStatus.model_validate(fields)

    def test_planned_without_a_release_is_refused(self) -> None:
        fields = self.valid_fields()
        fields["status"] = "planned"
        with pytest.raises(SERequestStatusPlannedWithoutRelease):
            RequestStatus.model_validate(fields)

    def test_planned_with_a_release_is_accepted(self) -> None:
        fields = self.valid_fields()
        fields["status"] = "planned"
        fields["release"] = "3.5.0"
        assert RequestStatus.model_validate(fields).release == "3.5.0"

    def test_declined_without_a_reason_is_refused(self) -> None:
        fields = self.valid_fields()
        fields["status"] = "declined"
        with pytest.raises(SERequestStatusDeclinedWithoutReason):
            RequestStatus.model_validate(fields)

    def test_declined_with_a_reason_is_accepted(self) -> None:
        fields = self.valid_fields()
        fields["status"] = "declined"
        fields["reason"] = "Out of scope."
        assert RequestStatus.model_validate(fields).reason == "Out of scope."

    @pytest.mark.parametrize(
        "error",
        [
            SERequestStatusDeclinedWithoutReason,
            SERequestStatusInvalidChangedAt,
            SERequestStatusInvalidReason,
            SERequestStatusInvalidRelease,
            SERequestStatusInvalidRequest,
            SERequestStatusInvalidStatus,
            SERequestStatusInvalidTitle,
            SERequestStatusPlannedWithoutRelease,
            SERequestStatusShippedWithoutRelease,
        ],
    )
    def test_every_exception_shares_the_model_base(self, error: Type[Exception]) -> None:
        assert issubclass(error, SEInvalidRequestStatusException)

    def test_the_model_base_is_not_a_value_error(self) -> None:
        assert not issubclass(SEInvalidRequestStatusException, ValueError)

    def test_a_field_error_is_raised_as_the_model_base(self) -> None:
        fields = self.valid_fields()
        fields["request"] = 0
        with pytest.raises(SEInvalidRequestStatusException):
            RequestStatus.model_validate(fields)

    def test_the_model_is_frozen(self) -> None:
        status = RequestStatus.model_validate(self.valid_fields())
        with pytest.raises(ValidationError):
            status.request = 3

    def test_rejects_unknown_keys(self) -> None:
        fields = self.valid_fields()
        fields["internal_note"] = "hidden"
        with pytest.raises(ValidationError):
            RequestStatus.model_validate(fields)

    def test_round_trip(self) -> None:
        status = RequestStatus(
            request=9,
            status=RequestState.SHIPPED,
            release="1.0.2",
            reason="Thanks.",
            title="A title",
            changed_at=self.CHANGED_AT,
        )
        dumped = status.model_dump(mode="json")
        assert dumped["status"] == "shipped"
        assert dumped["release"] == "1.0.2"
        assert dumped["reason"] == "Thanks."
        assert dumped["title"] == "A title"
        assert RequestStatus.model_validate(dumped) == status

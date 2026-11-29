from __future__ import annotations

from typing import Dict, Type

import pytest
from pydantic import JsonValue, ValidationError

from erp_devops.models.requests.enums import RequestState
from erp_devops.models.requests.exceptions import (
    SEInvalidRequestStatusException,
    SERequestStatusInvalidRelease,
    SERequestStatusInvalidRequest,
    SERequestStatusInvalidStatus,
    SERequestStatusShippedWithoutRelease,
)
from erp_devops.models.requests.request_status import RequestStatus


class TestRequestStatus:
    def valid_fields(self) -> Dict[str, JsonValue]:
        return {"request": 17, "status": "planned"}

    def test_defaults(self) -> None:
        status = RequestStatus.model_validate(self.valid_fields())
        assert status.request == 17
        assert status.status == RequestState.PLANNED
        assert status.release is None

    def test_full_valid_construction(self) -> None:
        status = RequestStatus(request=204, status=RequestState.SHIPPED, release="3.4.0")
        assert status.request == 204
        assert status.status is RequestState.SHIPPED
        assert status.release == "3.4.0"

    def test_none_becomes_the_default(self) -> None:
        fields = self.valid_fields()
        fields["release"] = None
        assert RequestStatus.model_validate(fields).release is None

    def test_a_release_is_stripped(self) -> None:
        fields = self.valid_fields()
        fields["release"] = "  10.20.30 "
        assert RequestStatus.model_validate(fields).release == "10.20.30"

    @pytest.mark.parametrize("state", ["received", "studied", "planned", "declined"])
    def test_a_status_other_than_shipped_needs_no_release(self, state: str) -> None:
        assert RequestStatus.model_validate({"request": 1, "status": state}).release is None

    @pytest.mark.parametrize("field", ["request", "status"])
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
        ],
    )
    def test_rejects_bad_values(self, field: str, value: JsonValue, error: Type[Exception]) -> None:
        fields = self.valid_fields()
        fields[field] = value
        with pytest.raises(error):
            RequestStatus.model_validate(fields)

    @pytest.mark.parametrize(
        "fields",
        [
            {"request": 5, "status": "shipped"},
            {"request": 5, "status": "shipped", "release": None},
        ],
    )
    def test_shipped_without_a_release_is_refused(self, fields: Dict[str, JsonValue]) -> None:
        with pytest.raises(SERequestStatusShippedWithoutRelease):
            RequestStatus.model_validate(fields)

    def test_every_field_exception_shares_the_model_base(self) -> None:
        with pytest.raises(SEInvalidRequestStatusException):
            RequestStatus.model_validate({"request": 0, "status": "planned"})

    def test_rejects_unknown_keys(self) -> None:
        fields = self.valid_fields()
        fields["internal_note"] = "hidden"
        with pytest.raises(ValidationError):
            RequestStatus.model_validate(fields)

    def test_round_trip(self) -> None:
        status = RequestStatus(request=9, status=RequestState.SHIPPED, release="1.0.2")
        dumped = status.model_dump(mode="json")
        assert dumped == {"request": 9, "status": "shipped", "release": "1.0.2"}
        assert RequestStatus.model_validate(dumped) == status

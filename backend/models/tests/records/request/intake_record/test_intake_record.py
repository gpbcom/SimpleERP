from __future__ import annotations

from typing import Dict, Type

import pytest
from pydantic import JsonValue, ValidationError

from erp_models.records.request.intake_record.exceptions import (
    SEIntakeRecordInvalidAdvisoryId,
    SEIntakeRecordInvalidFeatureNumber,
    SEIntakeRecordInvalidFiled,
    SEIntakeRecordInvalidRoute,
    SEIntakeRecordInvalidSubIssueLinked,
    SEIntakeRecordInvalidTicketId,
    SEIntakeRecordInvalidTicketNumber,
    SEInvalidIntakeRecordException,
)
from erp_models.records.request.intake_record.intake_record import IntakeRecord
from erp_models.schema.requests.request.intake_submission.enums import IntakeRoute
from erp_models.schema.requests.request.intake_submission.intake_submission import IntakeSubmission


class TestIntakeRecord:
    def submission_fields(self) -> Dict[str, JsonValue]:
        return {
            "submission_id": "sub-0001",
            "request": {"company": "acme", "reporter": "jane", "kind": "bug", "text": "The total is wrong."},
        }

    def valid_fields(self) -> Dict[str, JsonValue]:
        return {"submission": self.submission_fields(), "route": "public-issue"}

    def test_defaults(self) -> None:
        record = IntakeRecord.model_validate(self.valid_fields())
        assert record.submission == IntakeSubmission.model_validate(self.submission_fields())
        assert record.route is IntakeRoute.PUBLIC_ISSUE
        assert record.feature_number is None
        assert record.ticket_number is None
        assert record.ticket_id is None
        assert record.sub_issue_linked is False
        assert record.advisory_id is None
        assert record.filed is False

    def test_full_valid_construction(self) -> None:
        submission = IntakeSubmission.model_validate(self.submission_fields())
        record = IntakeRecord(
            submission=submission,
            route=IntakeRoute.PRIVATE_ADVISORY,
            feature_number=12,
            ticket_number=13,
            ticket_id=14,
            sub_issue_linked=True,
            advisory_id="GHSA-xxxx-yyyy-zzzz",
            filed=True,
        )
        assert record.submission == submission
        assert record.route is IntakeRoute.PRIVATE_ADVISORY
        assert (record.feature_number, record.ticket_number, record.ticket_id) == (12, 13, 14)
        assert record.sub_issue_linked is True
        assert record.advisory_id == "GHSA-xxxx-yyyy-zzzz"
        assert record.filed is True

    def test_the_record_is_frozen(self) -> None:
        record = IntakeRecord.model_validate(self.valid_fields())
        with pytest.raises(ValidationError):
            record.filed = True

    @pytest.mark.parametrize(
        ("field", "default"),
        [
            ("feature_number", None),
            ("ticket_number", None),
            ("ticket_id", None),
            ("sub_issue_linked", False),
            ("advisory_id", None),
            ("filed", False),
        ],
    )
    def test_none_becomes_the_default(self, field: str, default: JsonValue) -> None:
        fields = self.valid_fields()
        fields[field] = None
        assert getattr(IntakeRecord.model_validate(fields), field) == default

    def test_none_route_is_refused(self) -> None:
        fields = self.valid_fields()
        fields["route"] = None
        with pytest.raises(SEInvalidIntakeRecordException):
            IntakeRecord.model_validate(fields)

    @pytest.mark.parametrize("field", ["submission", "route"])
    def test_a_missing_required_field_is_refused(self, field: str) -> None:
        fields = self.valid_fields()
        del fields[field]
        with pytest.raises((ValidationError, SEInvalidIntakeRecordException)):
            IntakeRecord.model_validate(fields)

    @pytest.mark.parametrize(
        ("field", "value", "error"),
        [
            ("route", "email", SEIntakeRecordInvalidRoute),
            ("route", "", SEIntakeRecordInvalidRoute),
            ("route", 1, SEIntakeRecordInvalidRoute),
            ("feature_number", 0, SEIntakeRecordInvalidFeatureNumber),
            ("feature_number", -3, SEIntakeRecordInvalidFeatureNumber),
            ("feature_number", True, SEIntakeRecordInvalidFeatureNumber),
            ("feature_number", "7", SEIntakeRecordInvalidFeatureNumber),
            ("ticket_number", 0, SEIntakeRecordInvalidTicketNumber),
            ("ticket_number", True, SEIntakeRecordInvalidTicketNumber),
            ("ticket_number", 1.5, SEIntakeRecordInvalidTicketNumber),
            ("ticket_id", 0, SEIntakeRecordInvalidTicketId),
            ("ticket_id", False, SEIntakeRecordInvalidTicketId),
            ("ticket_id", "7", SEIntakeRecordInvalidTicketId),
            ("sub_issue_linked", "yes", SEIntakeRecordInvalidSubIssueLinked),
            ("sub_issue_linked", 1, SEIntakeRecordInvalidSubIssueLinked),
            ("advisory_id", "", SEIntakeRecordInvalidAdvisoryId),
            ("advisory_id", "   ", SEIntakeRecordInvalidAdvisoryId),
            ("advisory_id", 5, SEIntakeRecordInvalidAdvisoryId),
            ("filed", "yes", SEIntakeRecordInvalidFiled),
            ("filed", 0, SEIntakeRecordInvalidFiled),
        ],
    )
    def test_rejects_bad_values(self, field: str, value: JsonValue, error: Type[Exception]) -> None:
        fields = self.valid_fields()
        fields[field] = value
        with pytest.raises(error):
            IntakeRecord.model_validate(fields)

    @pytest.mark.parametrize(
        "error",
        [
            SEIntakeRecordInvalidRoute,
            SEIntakeRecordInvalidFeatureNumber,
            SEIntakeRecordInvalidTicketNumber,
            SEIntakeRecordInvalidTicketId,
            SEIntakeRecordInvalidSubIssueLinked,
            SEIntakeRecordInvalidAdvisoryId,
            SEIntakeRecordInvalidFiled,
        ],
    )
    def test_each_field_exception_is_a_model_exception(self, error: Type[Exception]) -> None:
        assert issubclass(error, SEInvalidIntakeRecordException)

    def test_rejects_unknown_keys(self) -> None:
        fields = self.valid_fields()
        fields["owner"] = "me"
        with pytest.raises(ValidationError):
            IntakeRecord.model_validate(fields)

    def test_round_trip(self) -> None:
        fields = self.valid_fields()
        fields["route"] = "person"
        fields["ticket_id"] = 4
        fields["filed"] = True
        record = IntakeRecord.model_validate(fields)
        dumped = record.model_dump(mode="json")
        assert dumped["route"] == "person"
        assert IntakeRecord.model_validate(dumped) == record

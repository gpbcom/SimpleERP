from __future__ import annotations

import base64
import json
from typing import Dict, Type

import pytest
from pydantic import JsonValue, ValidationError

from erp_models.base.opaque_id import OpaqueId
from erp_models.ids.company_id import CompanyId
from erp_models.ids.record_id import RecordId
from erp_models.records.request.enums import RequestKind
from erp_models.records.request.intake.bug_or_feature_request import BugOrFeatureRequest
from erp_models.records.request.screenshot.masked import MaskedScreenshot
from erp_models.schema.requests.request.intake.exceptions import (
    SEIntakeSubmissionInvalidCompanySectors,
    SEIntakeSubmissionInvalidExamples,
    SEIntakeSubmissionInvalidSecurity,
    SEIntakeSubmissionInvalidSubmissionId,
    SEInvalidIntakeSubmissionException,
)
from erp_models.schema.requests.request.intake.submission import IntakeSubmission


class TestIntakeSubmission:
    def request_fields(self) -> Dict[str, JsonValue]:
        return {"company": "acme", "reporter": "jane@acme.test", "kind": "bug", "text": "The total is wrong."}

    def png_base64(self) -> str:
        return base64.b64encode(b"\x89PNG\r\n\x1a\n" + b"\x00" * 16).decode("ascii")

    def valid_fields(self) -> Dict[str, JsonValue]:
        return {"submission_id": "sub-0001", "request": self.request_fields()}

    def test_defaults(self) -> None:
        submission = IntakeSubmission.model_validate(self.valid_fields())
        assert submission.submission_id == RecordId(value="sub-0001")
        assert submission.request == BugOrFeatureRequest.model_validate(self.request_fields())
        assert submission.examples == []
        assert submission.security is False
        assert submission.company_sectors == []
        assert submission.screenshot is None

    def test_full_valid_construction(self) -> None:
        screenshot = MaskedScreenshot(png_base64=self.png_base64())
        request = BugOrFeatureRequest(company="globex", reporter="sam", kind=RequestKind.FEATURE, text="Export it.")
        submission = IntakeSubmission(
            submission_id="Abc-123",
            request=request,
            examples=["a spreadsheet of orders", "a PDF"],
            security=True,
            company_sectors=["SC09", "SC01"],
            screenshot=screenshot,
        )
        assert submission.request == request
        assert submission.examples == ["a spreadsheet of orders", "a PDF"]
        assert submission.security is True
        assert submission.company_sectors == ["SC09", "SC01"]
        assert submission.screenshot == screenshot

    def test_the_submission_is_frozen(self) -> None:
        submission = IntakeSubmission.model_validate(self.valid_fields())
        with pytest.raises(ValidationError):
            submission.security = True

    def test_the_submission_id_is_stripped(self) -> None:
        fields = self.valid_fields()
        fields["submission_id"] = "  sub-1  "
        assert IntakeSubmission.model_validate(fields).submission_id == RecordId(value="sub-1")

    def test_a_submission_id_of_64_characters_is_accepted(self) -> None:
        fields = self.valid_fields()
        fields["submission_id"] = "a" * 64
        assert len(str(IntakeSubmission.model_validate(fields).submission_id)) == 64

    def test_examples_are_stripped(self) -> None:
        fields = self.valid_fields()
        fields["examples"] = ["  one  ", "two"]
        assert IntakeSubmission.model_validate(fields).examples == ["one", "two"]

    @pytest.mark.parametrize(
        ("field", "default"),
        [("examples", []), ("security", False), ("company_sectors", []), ("screenshot", None)],
    )
    def test_none_becomes_the_default(self, field: str, default: JsonValue) -> None:
        fields = self.valid_fields()
        fields[field] = None
        submission = IntakeSubmission.model_validate(fields)
        assert getattr(submission, field) == default

    @pytest.mark.parametrize("field", ["submission_id", "request"])
    def test_none_is_refused_where_there_is_no_default(self, field: str) -> None:
        fields = self.valid_fields()
        fields[field] = None
        with pytest.raises((SEInvalidIntakeSubmissionException, ValidationError)):
            IntakeSubmission.model_validate(fields)

    @pytest.mark.parametrize("field", ["submission_id", "request"])
    def test_a_missing_required_field_is_refused(self, field: str) -> None:
        fields = self.valid_fields()
        del fields[field]
        with pytest.raises(ValidationError):
            IntakeSubmission.model_validate(fields)

    @pytest.mark.parametrize(
        ("field", "value", "error"),
        [
            ("submission_id", "", SEIntakeSubmissionInvalidSubmissionId),
            ("submission_id", "   ", SEIntakeSubmissionInvalidSubmissionId),
            ("submission_id", "../x", SEIntakeSubmissionInvalidSubmissionId),
            ("submission_id", "a/b", SEIntakeSubmissionInvalidSubmissionId),
            ("submission_id", "a\\b", SEIntakeSubmissionInvalidSubmissionId),
            ("submission_id", "a b", SEIntakeSubmissionInvalidSubmissionId),
            ("submission_id", "a.json", SEIntakeSubmissionInvalidSubmissionId),
            ("submission_id", "a" * 65, SEIntakeSubmissionInvalidSubmissionId),
            ("submission_id", 12, SEIntakeSubmissionInvalidSubmissionId),
            ("submission_id", True, SEIntakeSubmissionInvalidSubmissionId),
            ("submission_id", ["a"], SEIntakeSubmissionInvalidSubmissionId),
            ("examples", "one example", SEIntakeSubmissionInvalidExamples),
            ("examples", [""], SEIntakeSubmissionInvalidExamples),
            ("examples", ["  "], SEIntakeSubmissionInvalidExamples),
            ("examples", [3], SEIntakeSubmissionInvalidExamples),
            ("security", "yes", SEIntakeSubmissionInvalidSecurity),
            ("security", 1, SEIntakeSubmissionInvalidSecurity),
            ("security", 0, SEIntakeSubmissionInvalidSecurity),
            ("company_sectors", "SC09", SEIntakeSubmissionInvalidCompanySectors),
            ("company_sectors", ["sc09"], SEIntakeSubmissionInvalidCompanySectors),
            ("company_sectors", ["SC9"], SEIntakeSubmissionInvalidCompanySectors),
            ("company_sectors", ["SC099"], SEIntakeSubmissionInvalidCompanySectors),
            ("company_sectors", ["XX09"], SEIntakeSubmissionInvalidCompanySectors),
            ("company_sectors", [""], SEIntakeSubmissionInvalidCompanySectors),
            ("company_sectors", [9], SEIntakeSubmissionInvalidCompanySectors),
        ],
    )
    def test_rejects_bad_values(self, field: str, value: JsonValue, error: Type[Exception]) -> None:
        fields = self.valid_fields()
        fields[field] = value
        with pytest.raises(error):
            IntakeSubmission.model_validate(fields)

    @pytest.mark.parametrize(
        "error",
        [
            SEIntakeSubmissionInvalidSubmissionId,
            SEIntakeSubmissionInvalidExamples,
            SEIntakeSubmissionInvalidSecurity,
            SEIntakeSubmissionInvalidCompanySectors,
        ],
    )
    def test_each_field_exception_is_a_model_exception(self, error: Type[Exception]) -> None:
        assert issubclass(error, SEInvalidIntakeSubmissionException)

    def test_rejects_unknown_keys(self) -> None:
        fields = self.valid_fields()
        fields["priority"] = "high"
        with pytest.raises(ValidationError):
            IntakeSubmission.model_validate(fields)

    def test_round_trip(self) -> None:
        fields = self.valid_fields()
        fields["examples"] = ["one"]
        fields["security"] = True
        fields["company_sectors"] = ["SC09"]
        fields["screenshot"] = {"png_base64": self.png_base64(), "regions": []}
        submission = IntakeSubmission.model_validate(fields)
        assert IntakeSubmission.model_validate(submission.model_dump(mode="json")) == submission

    @pytest.mark.parametrize(
        ("field", "kind"),
        [
            ("submission_id", RecordId),
        ],
    )
    def test_an_id_is_built_from_a_text_a_record_or_an_instance(self, field: str, kind: Type[OpaqueId]) -> None:
        text = self.sample_ids()[field]
        expected = kind(value=text)
        for given in (text, {"value": text}, expected):
            built = IntakeSubmission.model_validate({**self.valid_fields(), field: given})
            assert getattr(built, field) == expected
            assert type(getattr(built, field)) is kind

    @pytest.mark.parametrize(
        ("field", "kind"),
        [
            ("submission_id", RecordId),
        ],
    )
    def test_an_id_is_written_as_its_text(self, field: str, kind: Type[OpaqueId]) -> None:
        text = self.sample_ids()[field]
        built = IntakeSubmission.model_validate({**self.valid_fields(), field: text})
        assert built.model_dump()[field] == text
        assert built.model_dump(mode="json")[field] == text
        assert json.loads(built.model_dump_json())[field] == text
        assert IntakeSubmission.model_validate_json(built.model_dump_json()) == built

    @pytest.mark.parametrize(
        ("field", "kind", "error"),
        [
            ("submission_id", RecordId, SEIntakeSubmissionInvalidSubmissionId),
        ],
    )
    def test_an_id_of_another_kind_is_refused_with_the_field_exception(
        self, field: str, kind: Type[OpaqueId], error: Type[Exception]
    ) -> None:
        other = RecordId if kind is CompanyId else CompanyId
        with pytest.raises(error):
            IntakeSubmission.model_validate({**self.valid_fields(), field: other(value=self.sample_ids()[field])})

    def sample_ids(self) -> Dict[str, str]:
        return {"submission_id": "sub-0007"}

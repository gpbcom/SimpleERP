from __future__ import annotations

from typing import Dict, Type

import pytest
from pydantic import JsonValue, ValidationError

from erp_devops.models.bug_or_feature_requests.bug_or_feature_request import BugOrFeatureRequest
from erp_devops.models.bug_or_feature_requests.exceptions.bug_or_feature_request_exceptions import (
    SEBugOrFeatureRequestInvalidCompany,
    SEBugOrFeatureRequestInvalidKind,
    SEBugOrFeatureRequestInvalidReporter,
    SEBugOrFeatureRequestInvalidText,
    SEInvalidBugOrFeatureRequestException,
)
from erp_devops.models.requests.enums import RequestKind


class TestBugOrFeatureRequest:
    def valid_fields(self) -> Dict[str, JsonValue]:
        return {"company": "acme", "reporter": "jane@acme.test", "kind": "bug", "text": "The invoice total is wrong."}

    def test_defaults(self) -> None:
        request = BugOrFeatureRequest.model_validate(self.valid_fields())
        assert request.company == "acme"
        assert request.reporter == "jane@acme.test"
        assert request.kind == RequestKind.BUG
        assert request.text == "The invoice total is wrong."

    def test_full_valid_construction(self) -> None:
        request = BugOrFeatureRequest(
            company="globex",
            reporter="sam@globex.test",
            kind=RequestKind.FEATURE,
            text="Let me export orders to a spreadsheet.",
        )
        assert request.company == "globex"
        assert request.reporter == "sam@globex.test"
        assert request.kind is RequestKind.FEATURE
        assert request.text == "Let me export orders to a spreadsheet."

    @pytest.mark.parametrize("field", ["company", "reporter", "text"])
    def test_text_fields_are_stripped(self, field: str) -> None:
        fields = self.valid_fields()
        fields[field] = "  padded value  "
        request = BugOrFeatureRequest.model_validate(fields)
        assert getattr(request, field) == "padded value"

    @pytest.mark.parametrize("field", ["company", "reporter", "kind", "text"])
    def test_none_is_refused_because_no_field_has_a_default(self, field: str) -> None:
        fields = self.valid_fields()
        fields[field] = None
        with pytest.raises(SEInvalidBugOrFeatureRequestException):
            BugOrFeatureRequest.model_validate(fields)

    @pytest.mark.parametrize("field", ["company", "reporter", "kind", "text"])
    def test_a_missing_field_is_refused(self, field: str) -> None:
        fields = self.valid_fields()
        del fields[field]
        with pytest.raises(ValidationError):
            BugOrFeatureRequest.model_validate(fields)

    @pytest.mark.parametrize(
        ("field", "value", "error"),
        [
            ("company", "", SEBugOrFeatureRequestInvalidCompany),
            ("company", "   ", SEBugOrFeatureRequestInvalidCompany),
            ("company", 12, SEBugOrFeatureRequestInvalidCompany),
            ("company", True, SEBugOrFeatureRequestInvalidCompany),
            ("reporter", "", SEBugOrFeatureRequestInvalidReporter),
            ("reporter", "\t\n", SEBugOrFeatureRequestInvalidReporter),
            ("reporter", 3.5, SEBugOrFeatureRequestInvalidReporter),
            ("reporter", ["jane"], SEBugOrFeatureRequestInvalidReporter),
            ("kind", "", SEBugOrFeatureRequestInvalidKind),
            ("kind", "question", SEBugOrFeatureRequestInvalidKind),
            ("kind", 1, SEBugOrFeatureRequestInvalidKind),
            ("kind", False, SEBugOrFeatureRequestInvalidKind),
            ("text", "", SEBugOrFeatureRequestInvalidText),
            ("text", "  \n ", SEBugOrFeatureRequestInvalidText),
            ("text", 42, SEBugOrFeatureRequestInvalidText),
            ("text", {"a": "b"}, SEBugOrFeatureRequestInvalidText),
        ],
    )
    def test_rejects_bad_values(self, field: str, value: JsonValue, error: Type[Exception]) -> None:
        fields = self.valid_fields()
        fields[field] = value
        with pytest.raises(error):
            BugOrFeatureRequest.model_validate(fields)

    def test_rejects_unknown_keys(self) -> None:
        fields = self.valid_fields()
        fields["priority"] = "high"
        with pytest.raises(ValidationError):
            BugOrFeatureRequest.model_validate(fields)

    def test_round_trip(self) -> None:
        request = BugOrFeatureRequest.model_validate(self.valid_fields())
        dumped = request.model_dump(mode="json")
        assert dumped["kind"] == "bug"
        assert BugOrFeatureRequest.model_validate(dumped) == request

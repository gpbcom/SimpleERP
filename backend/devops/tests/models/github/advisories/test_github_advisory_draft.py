from __future__ import annotations

from typing import Dict, Type

import pytest
from pydantic import JsonValue, ValidationError

from erp_devops.models.github.advisories.exceptions import (
    SEGithubAdvisoryDraftInvalidDescription,
    SEGithubAdvisoryDraftInvalidSummary,
    SEInvalidGithubAdvisoryDraftException,
)
from erp_devops.models.github.advisories.github_advisory_draft import GithubAdvisoryDraft


class TestGithubAdvisoryDraft:
    def valid_fields(self) -> Dict[str, JsonValue]:
        return {"summary": "Token leak in the export", "description": "The export writes a token to its log."}

    def test_defaults(self) -> None:
        assert GithubAdvisoryDraft.SUMMARY_MAX == 1024
        assert GithubAdvisoryDraft.DESCRIPTION_MAX == 65536
        draft = GithubAdvisoryDraft.model_validate(self.valid_fields())
        assert draft.summary == "Token leak in the export"
        assert draft.description == "The export writes a token to its log."

    def test_full_valid_construction(self) -> None:
        draft = GithubAdvisoryDraft(summary="A summary", description="A description")
        assert (draft.summary, draft.description) == ("A summary", "A description")

    @pytest.mark.parametrize("field", ["summary", "description"])
    def test_none_is_refused_because_no_field_has_a_default(self, field: str) -> None:
        fields = self.valid_fields()
        fields[field] = None
        with pytest.raises(SEInvalidGithubAdvisoryDraftException):
            GithubAdvisoryDraft.model_validate(fields)

    @pytest.mark.parametrize("field", ["summary", "description"])
    def test_a_missing_field_is_refused(self, field: str) -> None:
        fields = self.valid_fields()
        del fields[field]
        with pytest.raises(ValidationError):
            GithubAdvisoryDraft.model_validate(fields)

    @pytest.mark.parametrize(
        ("field", "value", "error"),
        [
            ("summary", "", SEGithubAdvisoryDraftInvalidSummary),
            ("summary", "   ", SEGithubAdvisoryDraftInvalidSummary),
            ("summary", 12, SEGithubAdvisoryDraftInvalidSummary),
            ("summary", True, SEGithubAdvisoryDraftInvalidSummary),
            ("summary", "s" * 1025, SEGithubAdvisoryDraftInvalidSummary),
            ("description", "", SEGithubAdvisoryDraftInvalidDescription),
            ("description", "\n\t", SEGithubAdvisoryDraftInvalidDescription),
            ("description", 3.5, SEGithubAdvisoryDraftInvalidDescription),
            ("description", ["a"], SEGithubAdvisoryDraftInvalidDescription),
            ("description", "d" * 65537, SEGithubAdvisoryDraftInvalidDescription),
        ],
    )
    def test_rejects_bad_values(self, field: str, value: JsonValue, error: Type[Exception]) -> None:
        fields = self.valid_fields()
        fields[field] = value
        with pytest.raises(error):
            GithubAdvisoryDraft.model_validate(fields)

    @pytest.mark.parametrize(("field", "size"), [("summary", 1024), ("description", 65536)])
    def test_the_maximum_length_is_accepted(self, field: str, size: int) -> None:
        fields = self.valid_fields()
        fields[field] = "x" * size
        assert len(getattr(GithubAdvisoryDraft.model_validate(fields), field)) == size

    def test_rejects_unknown_keys(self) -> None:
        fields = self.valid_fields()
        fields["severity"] = "high"
        with pytest.raises(ValidationError):
            GithubAdvisoryDraft.model_validate(fields)

    def test_the_model_is_frozen(self) -> None:
        draft = GithubAdvisoryDraft.model_validate(self.valid_fields())
        with pytest.raises(ValidationError):
            draft.summary = "Another"

    def test_round_trip(self) -> None:
        draft = GithubAdvisoryDraft.model_validate(self.valid_fields())
        dumped = draft.model_dump(mode="json")
        assert GithubAdvisoryDraft.model_validate(dumped) == draft

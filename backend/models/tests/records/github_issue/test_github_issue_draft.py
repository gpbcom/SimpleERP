from __future__ import annotations

from typing import Dict, Type

import pytest
from pydantic import JsonValue, ValidationError

from erp_models.records.github_issue.enums import UserLabel
from erp_models.records.github_issue.exceptions import (
    SEGithubIssueDraftInvalidBody,
    SEGithubIssueDraftInvalidLabels,
    SEGithubIssueDraftInvalidTitle,
    SEInvalidGithubIssueDraftException,
)
from erp_models.records.github_issue.github_issue_draft import GithubIssueDraft


class TestGithubIssueDraft:
    def valid_fields(self) -> Dict[str, JsonValue]:
        return {
            "title": "The invoice total is wrong",
            "body": "Reported by jane@acme.test.",
            "labels": ["USER", "USER-REPORTED-BUG"],
        }

    def test_defaults(self) -> None:
        assert GithubIssueDraft.TITLE_MAX == 256
        assert GithubIssueDraft.BODY_MAX == 65536
        draft = GithubIssueDraft.model_validate(self.valid_fields())
        assert draft.title == "The invoice total is wrong"
        assert draft.body == "Reported by jane@acme.test."
        assert draft.labels == [UserLabel.USER, UserLabel.USER_REPORTED_BUG]

    def test_full_valid_construction(self) -> None:
        draft = GithubIssueDraft(
            title="Export orders",
            body="Let me export orders.",
            labels=[UserLabel.USER, UserLabel.USER_FEATURE_REQUEST, UserLabel.NEEDS_MAINTAINER_APPROVAL],
        )
        assert draft.labels[1] is UserLabel.USER_FEATURE_REQUEST

    @pytest.mark.parametrize("field", ["title", "body"])
    def test_text_fields_are_stripped(self, field: str) -> None:
        fields = self.valid_fields()
        fields[field] = "  padded value \n"
        assert getattr(GithubIssueDraft.model_validate(fields), field) == "padded value"

    @pytest.mark.parametrize("field", ["title", "body", "labels"])
    def test_none_is_refused_because_no_field_has_a_default(self, field: str) -> None:
        fields = self.valid_fields()
        fields[field] = None
        with pytest.raises(SEInvalidGithubIssueDraftException):
            GithubIssueDraft.model_validate(fields)

    @pytest.mark.parametrize("field", ["title", "body", "labels"])
    def test_a_missing_field_is_refused(self, field: str) -> None:
        fields = self.valid_fields()
        del fields[field]
        with pytest.raises(ValidationError):
            GithubIssueDraft.model_validate(fields)

    @pytest.mark.parametrize(
        ("field", "value", "error"),
        [
            ("title", "", SEGithubIssueDraftInvalidTitle),
            ("title", "  \n", SEGithubIssueDraftInvalidTitle),
            ("title", 12, SEGithubIssueDraftInvalidTitle),
            ("title", True, SEGithubIssueDraftInvalidTitle),
            ("title", "t" * 257, SEGithubIssueDraftInvalidTitle),
            ("body", "", SEGithubIssueDraftInvalidBody),
            ("body", "\t", SEGithubIssueDraftInvalidBody),
            ("body", 3.5, SEGithubIssueDraftInvalidBody),
            ("body", "b" * 65537, SEGithubIssueDraftInvalidBody),
            ("labels", [], SEGithubIssueDraftInvalidLabels),
            ("labels", "USER", SEGithubIssueDraftInvalidLabels),
            ("labels", ["bug"], SEGithubIssueDraftInvalidLabels),
            ("labels", [1], SEGithubIssueDraftInvalidLabels),
            ("labels", ["USER", "USER"], SEGithubIssueDraftInvalidLabels),
            ("labels", ["USER-FEATURE-REQUEST", "USER-REPORTED-BUG"], SEGithubIssueDraftInvalidLabels),
        ],
    )
    def test_rejects_bad_values(self, field: str, value: JsonValue, error: Type[Exception]) -> None:
        fields = self.valid_fields()
        fields[field] = value
        with pytest.raises(error):
            GithubIssueDraft.model_validate(fields)

    @pytest.mark.parametrize(("field", "size"), [("title", 256), ("body", 65536)])
    def test_the_maximum_length_is_accepted(self, field: str, size: int) -> None:
        fields = self.valid_fields()
        fields[field] = "x" * size
        assert len(getattr(GithubIssueDraft.model_validate(fields), field)) == size

    def test_rejects_unknown_keys(self) -> None:
        fields = self.valid_fields()
        fields["assignee"] = "jane"
        with pytest.raises(ValidationError):
            GithubIssueDraft.model_validate(fields)

    def test_the_model_is_frozen(self) -> None:
        draft = GithubIssueDraft.model_validate(self.valid_fields())
        with pytest.raises(ValidationError):
            draft.title = "Another"

    def test_round_trip(self) -> None:
        draft = GithubIssueDraft.model_validate(self.valid_fields())
        dumped = draft.model_dump(mode="json")
        assert dumped["labels"] == ["USER", "USER-REPORTED-BUG"]
        assert GithubIssueDraft.model_validate(dumped) == draft

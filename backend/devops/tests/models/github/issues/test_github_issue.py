from __future__ import annotations

from typing import Dict, Type

import pytest
from pydantic import JsonValue, ValidationError

from erp_devops.models.github.issues.exceptions import (
    SEGithubIssueInvalidHtmlUrl,
    SEGithubIssueInvalidId,
    SEGithubIssueInvalidNumber,
    SEInvalidGithubIssueException,
)
from erp_devops.models.github.issues.github_issue import GithubIssue


class TestGithubIssue:
    def valid_fields(self) -> Dict[str, JsonValue]:
        return {"id": 9001, "number": 42, "html_url": "https://github.com/acme/repo/issues/42"}

    def test_defaults(self) -> None:
        issue = GithubIssue()
        assert issue.id == 0
        assert issue.number == 0
        assert issue.html_url == ""

    def test_full_valid_construction(self) -> None:
        issue = GithubIssue(id=9001, number=42, html_url="https://github.com/acme/repo/issues/42")
        assert (issue.id, issue.number) == (9001, 42)
        assert issue.html_url == "https://github.com/acme/repo/issues/42"

    @pytest.mark.parametrize("field", ["id", "number", "html_url"])
    def test_none_becomes_the_default(self, field: str) -> None:
        fields = self.valid_fields()
        fields[field] = None
        issue = GithubIssue.model_validate(fields)
        assert getattr(issue, field) == GithubIssue().model_dump()[field]

    @pytest.mark.parametrize(
        ("field", "value", "error"),
        [
            ("id", -1, SEGithubIssueInvalidId),
            ("id", True, SEGithubIssueInvalidId),
            ("id", "9001", SEGithubIssueInvalidId),
            ("id", 1.5, SEGithubIssueInvalidId),
            ("number", -1, SEGithubIssueInvalidNumber),
            ("number", False, SEGithubIssueInvalidNumber),
            ("number", "42", SEGithubIssueInvalidNumber),
            ("html_url", 12, SEGithubIssueInvalidHtmlUrl),
            ("html_url", True, SEGithubIssueInvalidHtmlUrl),
            ("html_url", ["a"], SEGithubIssueInvalidHtmlUrl),
        ],
    )
    def test_rejects_bad_values(self, field: str, value: JsonValue, error: Type[Exception]) -> None:
        fields = self.valid_fields()
        fields[field] = value
        with pytest.raises(error):
            GithubIssue.model_validate(fields)

    def test_a_bad_value_is_an_invalid_issue_exception(self) -> None:
        with pytest.raises(SEInvalidGithubIssueException):
            GithubIssue.model_validate({"id": -5})

    def test_rejects_unknown_keys(self) -> None:
        fields = self.valid_fields()
        fields["state"] = "open"
        with pytest.raises(ValidationError):
            GithubIssue.model_validate(fields)

    def test_the_model_is_frozen(self) -> None:
        issue = GithubIssue.model_validate(self.valid_fields())
        with pytest.raises(ValidationError):
            issue.number = 7

    def test_round_trip(self) -> None:
        issue = GithubIssue.model_validate(self.valid_fields())
        assert GithubIssue.model_validate(issue.model_dump(mode="json")) == issue

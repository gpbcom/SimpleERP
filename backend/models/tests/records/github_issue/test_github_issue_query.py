from __future__ import annotations

# Standard library imports
from typing import Dict, Type

# Third-party imports
import pytest
from pydantic import JsonValue, ValidationError

# First-party imports
from erp_models.records.github_issue.exceptions import (
    SEGithubIssueQueryInvalidLabel,
    SEInvalidGithubIssueQueryException,
)
from erp_models.records.github_issue.github_issue_query import GithubIssueQuery


class TestGithubIssueQuery:
    def valid_fields(self) -> Dict[str, JsonValue]:
        return {"label": "USER-REPORTED-BUG"}

    def test_defaults(self) -> None:
        with pytest.raises((ValidationError, SEInvalidGithubIssueQueryException)):
            GithubIssueQuery.model_validate({})

    def test_full_valid_construction(self) -> None:
        assert GithubIssueQuery.model_validate(self.valid_fields()).label == "USER-REPORTED-BUG"

    def test_the_label_is_stripped(self) -> None:
        assert GithubIssueQuery(label="  late  ").label == "late"

    @pytest.mark.parametrize(
        ("name", "value", "error"),
        [
            ("label", None, SEGithubIssueQueryInvalidLabel),
            ("label", "", SEGithubIssueQueryInvalidLabel),
            ("label", "   ", SEGithubIssueQueryInvalidLabel),
            ("label", 3, SEGithubIssueQueryInvalidLabel),
            ("label", True, SEGithubIssueQueryInvalidLabel),
            ("label", ["a"], SEGithubIssueQueryInvalidLabel),
        ],
    )
    def test_rejects_bad_values(self, name: str, value: JsonValue, error: Type[Exception]) -> None:
        with pytest.raises(error) as raised:
            GithubIssueQuery.model_validate({name: value})
        assert isinstance(raised.value, SEInvalidGithubIssueQueryException)

    def test_rejects_unknown_keys(self) -> None:
        values = self.valid_fields()
        values["state"] = "open"
        with pytest.raises(ValidationError):
            GithubIssueQuery.model_validate(values)

    def test_the_model_is_frozen(self) -> None:
        query = GithubIssueQuery.model_validate(self.valid_fields())
        with pytest.raises(ValidationError):
            query.label = "other"

    def test_round_trip(self) -> None:
        query = GithubIssueQuery.model_validate(self.valid_fields())
        assert GithubIssueQuery.model_validate(query.model_dump()) == query
        assert GithubIssueQuery.model_validate_json(query.model_dump_json()) == query

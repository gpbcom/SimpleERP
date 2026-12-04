from __future__ import annotations

# Standard library imports
from typing import Dict, Type

# Third-party imports
import pytest
from pydantic import JsonValue, ValidationError

# First-party imports
from erp_models.records.github_sub_issue_link.exceptions import (
    SEGithubSubIssueLinkInvalidSubIssueId,
    SEInvalidGithubSubIssueLinkException,
)
from erp_models.records.github_sub_issue_link.github_sub_issue_link import GithubSubIssueLink


class TestGithubSubIssueLink:
    def valid_fields(self) -> Dict[str, JsonValue]:
        return {"sub_issue_id": 9001}

    def test_defaults(self) -> None:
        with pytest.raises((ValidationError, SEInvalidGithubSubIssueLinkException)):
            GithubSubIssueLink.model_validate({})

    def test_the_bound_is_one(self) -> None:
        assert GithubSubIssueLink.SUB_ISSUE_ID_MIN == 1

    def test_full_valid_construction(self) -> None:
        assert GithubSubIssueLink.model_validate(self.valid_fields()).sub_issue_id == 9001

    def test_the_first_id_is_accepted(self) -> None:
        assert GithubSubIssueLink(sub_issue_id=1).sub_issue_id == 1

    @pytest.mark.parametrize(
        ("name", "value", "error"),
        [
            ("sub_issue_id", None, SEGithubSubIssueLinkInvalidSubIssueId),
            ("sub_issue_id", 0, SEGithubSubIssueLinkInvalidSubIssueId),
            ("sub_issue_id", -4, SEGithubSubIssueLinkInvalidSubIssueId),
            ("sub_issue_id", True, SEGithubSubIssueLinkInvalidSubIssueId),
            ("sub_issue_id", "9001", SEGithubSubIssueLinkInvalidSubIssueId),
            ("sub_issue_id", 1.5, SEGithubSubIssueLinkInvalidSubIssueId),
        ],
    )
    def test_rejects_bad_values(self, name: str, value: JsonValue, error: Type[Exception]) -> None:
        with pytest.raises(error) as raised:
            GithubSubIssueLink.model_validate({name: value})
        assert isinstance(raised.value, SEInvalidGithubSubIssueLinkException)

    def test_rejects_unknown_keys(self) -> None:
        values = self.valid_fields()
        values["unknown"] = 1
        with pytest.raises(ValidationError):
            GithubSubIssueLink.model_validate(values)

    def test_the_model_is_frozen(self) -> None:
        link = GithubSubIssueLink.model_validate(self.valid_fields())
        with pytest.raises(ValidationError):
            link.sub_issue_id = 2

    def test_round_trip(self) -> None:
        link = GithubSubIssueLink.model_validate(self.valid_fields())
        assert GithubSubIssueLink.model_validate(link.model_dump()) == link
        assert GithubSubIssueLink.model_validate_json(link.model_dump_json()) == link

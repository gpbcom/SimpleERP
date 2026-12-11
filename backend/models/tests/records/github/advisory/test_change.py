from __future__ import annotations

from typing import Dict, Type

import pytest
from pydantic import JsonValue, ValidationError

from erp_models.records.github.advisory.change import GithubAdvisoryChange
from erp_models.records.github.advisory.enums import GithubAdvisoryState
from erp_models.records.github.advisory.exceptions import (
    SEGithubAdvisoryChangeInvalidState,
    SEInvalidGithubAdvisoryChangeException,
)


class TestGithubAdvisoryChange:
    def test_defaults(self) -> None:
        with pytest.raises(SEGithubAdvisoryChangeInvalidState):
            GithubAdvisoryChange.model_validate({})

    @pytest.mark.parametrize("value", ["closed", "published", GithubAdvisoryState.CLOSED])
    def test_full_valid_construction(self, value: str) -> None:
        assert GithubAdvisoryChange(state=value).state == GithubAdvisoryState(value)

    def test_none_is_refused_because_the_state_has_no_default(self) -> None:
        with pytest.raises(SEGithubAdvisoryChangeInvalidState):
            GithubAdvisoryChange(state=None)

    @pytest.mark.parametrize("value", ["draft", "", 3, True, []])
    def test_rejects_bad_values(self, value: JsonValue) -> None:
        error: Type[Exception] = SEGithubAdvisoryChangeInvalidState
        with pytest.raises(error) as raised:
            GithubAdvisoryChange(state=value)
        assert isinstance(raised.value, SEInvalidGithubAdvisoryChangeException)

    def test_rejects_unknown_keys(self) -> None:
        fields: Dict[str, JsonValue] = {"state": "closed", "colour": "red"}
        with pytest.raises(ValidationError):
            GithubAdvisoryChange.model_validate(fields)

    def test_round_trip(self) -> None:
        change = GithubAdvisoryChange(state="published")
        assert GithubAdvisoryChange(**change.model_dump()) == change
        assert GithubAdvisoryChange.model_validate_json(change.model_dump_json()) == change

    def test_a_change_is_frozen(self) -> None:
        change = GithubAdvisoryChange(state="closed")
        with pytest.raises(ValidationError):
            change.state = GithubAdvisoryState.PUBLISHED

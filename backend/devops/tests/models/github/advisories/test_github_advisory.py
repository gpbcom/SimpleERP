from __future__ import annotations

from typing import Dict, Type

import pytest
from pydantic import JsonValue, ValidationError

from erp_devops.models.github.advisories.exceptions import (
    SEGithubAdvisoryInvalidGhsaId,
    SEGithubAdvisoryInvalidHtmlUrl,
    SEInvalidGithubAdvisoryException,
)
from erp_devops.models.github.advisories.github_advisory import GithubAdvisory


class TestGithubAdvisory:
    def valid_fields(self) -> Dict[str, JsonValue]:
        return {"ghsa_id": "GHSA-xxxx-yyyy-zzzz", "html_url": "https://github.com/acme/repo/security/advisories/1"}

    def test_defaults(self) -> None:
        advisory = GithubAdvisory()
        assert advisory.ghsa_id == ""
        assert advisory.html_url == ""

    def test_full_valid_construction(self) -> None:
        advisory = GithubAdvisory(
            ghsa_id="GHSA-xxxx-yyyy-zzzz", html_url="https://github.com/a/b/security/advisories/1"
        )
        assert advisory.ghsa_id == "GHSA-xxxx-yyyy-zzzz"
        assert advisory.html_url == "https://github.com/a/b/security/advisories/1"

    @pytest.mark.parametrize("field", ["ghsa_id", "html_url"])
    def test_none_becomes_the_default(self, field: str) -> None:
        fields = self.valid_fields()
        fields[field] = None
        assert getattr(GithubAdvisory.model_validate(fields), field) == ""

    @pytest.mark.parametrize(
        ("field", "value", "error"),
        [
            ("ghsa_id", 12, SEGithubAdvisoryInvalidGhsaId),
            ("ghsa_id", True, SEGithubAdvisoryInvalidGhsaId),
            ("ghsa_id", ["a"], SEGithubAdvisoryInvalidGhsaId),
            ("html_url", 3.5, SEGithubAdvisoryInvalidHtmlUrl),
            ("html_url", False, SEGithubAdvisoryInvalidHtmlUrl),
            ("html_url", {"a": "b"}, SEGithubAdvisoryInvalidHtmlUrl),
        ],
    )
    def test_rejects_bad_values(self, field: str, value: JsonValue, error: Type[Exception]) -> None:
        fields = self.valid_fields()
        fields[field] = value
        with pytest.raises(error):
            GithubAdvisory.model_validate(fields)

    def test_a_bad_value_is_an_invalid_advisory_exception(self) -> None:
        with pytest.raises(SEInvalidGithubAdvisoryException):
            GithubAdvisory.model_validate({"ghsa_id": 1})

    def test_rejects_unknown_keys(self) -> None:
        fields = self.valid_fields()
        fields["severity"] = "high"
        with pytest.raises(ValidationError):
            GithubAdvisory.model_validate(fields)

    def test_the_model_is_frozen(self) -> None:
        advisory = GithubAdvisory.model_validate(self.valid_fields())
        with pytest.raises(ValidationError):
            advisory.ghsa_id = "GHSA-other"

    def test_round_trip(self) -> None:
        advisory = GithubAdvisory.model_validate(self.valid_fields())
        assert GithubAdvisory.model_validate(advisory.model_dump(mode="json")) == advisory

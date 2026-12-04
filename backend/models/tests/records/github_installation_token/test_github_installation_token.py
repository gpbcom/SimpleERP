from __future__ import annotations

from typing import Dict, Type

import pytest
from pydantic import JsonValue, ValidationError

from erp_models.records.github_installation_token.exceptions import (
    SEGithubInstallationTokenInvalidExpiresAt,
    SEGithubInstallationTokenInvalidToken,
    SEInvalidGithubInstallationTokenException,
)
from erp_models.records.github_installation_token.github_installation_token import GithubInstallationToken


class TestGithubInstallationToken:
    def valid_fields(self) -> Dict[str, JsonValue]:
        return {"token": "ghs_example", "expires_at": "2026-11-28T12:00:00Z"}

    def test_defaults(self) -> None:
        token = GithubInstallationToken()
        assert token.token == ""
        assert token.expires_at == ""

    def test_full_valid_construction(self) -> None:
        token = GithubInstallationToken(token="ghs_example", expires_at="2026-11-28T12:00:00Z")
        assert token.token == "ghs_example"
        assert token.expires_at == "2026-11-28T12:00:00Z"

    @pytest.mark.parametrize("field", ["token", "expires_at"])
    def test_none_becomes_the_default(self, field: str) -> None:
        fields = self.valid_fields()
        fields[field] = None
        assert getattr(GithubInstallationToken.model_validate(fields), field) == ""

    @pytest.mark.parametrize(
        ("field", "value", "error"),
        [
            ("token", 12, SEGithubInstallationTokenInvalidToken),
            ("token", True, SEGithubInstallationTokenInvalidToken),
            ("token", ["a"], SEGithubInstallationTokenInvalidToken),
            ("expires_at", 3.5, SEGithubInstallationTokenInvalidExpiresAt),
            ("expires_at", False, SEGithubInstallationTokenInvalidExpiresAt),
            ("expires_at", {"a": "b"}, SEGithubInstallationTokenInvalidExpiresAt),
        ],
    )
    def test_rejects_bad_values(self, field: str, value: JsonValue, error: Type[Exception]) -> None:
        fields = self.valid_fields()
        fields[field] = value
        with pytest.raises(error):
            GithubInstallationToken.model_validate(fields)

    def test_a_bad_value_is_an_invalid_token_exception(self) -> None:
        with pytest.raises(SEInvalidGithubInstallationTokenException):
            GithubInstallationToken.model_validate({"token": 1})

    def test_rejects_unknown_keys(self) -> None:
        fields = self.valid_fields()
        fields["permissions"] = "all"
        with pytest.raises(ValidationError):
            GithubInstallationToken.model_validate(fields)

    def test_the_model_is_frozen(self) -> None:
        token = GithubInstallationToken.model_validate(self.valid_fields())
        with pytest.raises(ValidationError):
            token.token = "other"

    def test_round_trip(self) -> None:
        token = GithubInstallationToken.model_validate(self.valid_fields())
        assert GithubInstallationToken.model_validate(token.model_dump(mode="json")) == token

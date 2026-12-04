from __future__ import annotations

# Standard library imports
from typing import Dict, Type

# Third-party imports
import pytest
from pydantic import JsonValue, ValidationError

# First-party imports
from erp_models.configuration.github_app_config.exceptions.github_app_config_exceptions import (
    SEGithubAppConfigInvalidApiUrl,
    SEGithubAppConfigInvalidAppId,
    SEGithubAppConfigInvalidInstallationId,
    SEGithubAppConfigInvalidOwner,
    SEGithubAppConfigInvalidPrivateKeyKey,
    SEGithubAppConfigInvalidRepository,
    SEGithubAppConfigInvalidTimeoutS,
    SEInvalidGithubAppConfigException,
)
from erp_models.configuration.github_app_config.github_app_config import GithubAppConfig


class TestGithubAppConfig:
    def test_defaults(self) -> None:
        config = GithubAppConfig()
        assert config.api_url == "https://api.github.com"
        assert config.owner == "gpbcom"
        assert config.repository == "SimpleERP"
        assert config.app_id is None
        assert config.installation_id is None
        assert config.private_key_key == "devops-intake-app-private-key"
        assert config.timeout_s == 10.0

    def test_the_bounds_of_the_timeout_are_written_as_class_variables(self) -> None:
        assert GithubAppConfig.TIMEOUT_S_MIN == 0.1
        assert GithubAppConfig.TIMEOUT_S_MAX == 60

    def test_full_valid_construction(self) -> None:
        config = GithubAppConfig(
            api_url="http://localhost:8080/",
            owner="acme",
            repository="Tool",
            app_id=12,
            installation_id=34,
            private_key_key="my-secret-entry",
            timeout_s=2.5,
        )
        assert config.api_url == "http://localhost:8080"
        assert config.owner == "acme"
        assert config.repository == "Tool"
        assert config.app_id == 12
        assert config.installation_id == 34
        assert config.private_key_key == "my-secret-entry"
        assert config.timeout_s == 2.5

    @pytest.mark.parametrize(
        "name",
        ["api_url", "owner", "repository", "app_id", "installation_id", "private_key_key", "timeout_s"],
    )
    def test_none_becomes_the_default(self, name: str) -> None:
        values: Dict[str, JsonValue] = {name: None}
        assert getattr(GithubAppConfig(**values), name) == getattr(GithubAppConfig(), name)

    @pytest.mark.parametrize(
        ("name", "value", "error"),
        [
            ("api_url", "", SEGithubAppConfigInvalidApiUrl),
            ("api_url", "ftp://api.github.com", SEGithubAppConfigInvalidApiUrl),
            ("api_url", "api.github.com", SEGithubAppConfigInvalidApiUrl),
            ("api_url", 5, SEGithubAppConfigInvalidApiUrl),
            ("owner", "", SEGithubAppConfigInvalidOwner),
            ("owner", "   ", SEGithubAppConfigInvalidOwner),
            ("owner", 5, SEGithubAppConfigInvalidOwner),
            ("repository", "", SEGithubAppConfigInvalidRepository),
            ("repository", 5, SEGithubAppConfigInvalidRepository),
            ("app_id", 0, SEGithubAppConfigInvalidAppId),
            ("app_id", -3, SEGithubAppConfigInvalidAppId),
            ("app_id", True, SEGithubAppConfigInvalidAppId),
            ("app_id", "12", SEGithubAppConfigInvalidAppId),
            ("app_id", 1.5, SEGithubAppConfigInvalidAppId),
            ("installation_id", 0, SEGithubAppConfigInvalidInstallationId),
            ("installation_id", True, SEGithubAppConfigInvalidInstallationId),
            ("installation_id", "12", SEGithubAppConfigInvalidInstallationId),
            ("private_key_key", "", SEGithubAppConfigInvalidPrivateKeyKey),
            ("private_key_key", "   ", SEGithubAppConfigInvalidPrivateKeyKey),
            ("private_key_key", 5, SEGithubAppConfigInvalidPrivateKeyKey),
            ("private_key_key", "-----BEGIN RSA PRIVATE KEY-----\nabc", SEGithubAppConfigInvalidPrivateKeyKey),
            ("timeout_s", 0.05, SEGithubAppConfigInvalidTimeoutS),
            ("timeout_s", 61, SEGithubAppConfigInvalidTimeoutS),
            ("timeout_s", True, SEGithubAppConfigInvalidTimeoutS),
            ("timeout_s", "10", SEGithubAppConfigInvalidTimeoutS),
        ],
    )
    def test_rejects_bad_values(self, name: str, value: JsonValue, error: Type[Exception]) -> None:
        values: Dict[str, JsonValue] = {name: value}
        with pytest.raises(error) as raised:
            GithubAppConfig(**values)
        assert isinstance(raised.value, SEInvalidGithubAppConfigException)

    @pytest.mark.parametrize("value", [0.1, 10.0, 60.0])
    def test_the_timeout_accepts_its_bounds(self, value: float) -> None:
        assert GithubAppConfig(timeout_s=value).timeout_s == value

    def test_rejects_unknown_keys(self) -> None:
        with pytest.raises(ValidationError):
            GithubAppConfig.model_validate({"unknown": 1})

    def test_round_trip(self) -> None:
        config = GithubAppConfig(app_id=7, installation_id=8, timeout_s=3.0)
        assert GithubAppConfig.model_validate(config.model_dump()) == config
        assert GithubAppConfig.model_validate_json(config.model_dump_json()) == config

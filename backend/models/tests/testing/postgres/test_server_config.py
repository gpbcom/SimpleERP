from __future__ import annotations

from typing import Dict, Type

import pytest
from pydantic import JsonValue, ValidationError

from erp_models.testing.postgres.exceptions import (
    SEPostgresServerConfigInvalidDatabase,
    SEPostgresServerConfigInvalidStartTimeoutS,
    SEPostgresServerConfigInvalidUser,
)
from erp_models.testing.postgres.server_config import PostgresServerConfig


class TestPostgresServerConfig:
    """The tests of ``PostgresServerConfig``, the settings of the PostgreSQL server the tests start."""

    def test_defaults(self) -> None:
        """Check that an empty configuration names ``erp_test`` and waits 30 seconds for the server."""
        config = PostgresServerConfig()
        assert config.database == "erp_test"
        assert config.user == "erp_test"
        assert config.start_timeout_s == 30.0

    def test_the_bounds_of_the_start_timeout(self) -> None:
        """Check that the start timeout is bounded to 0.1 to 300 seconds, so no test waits for ever."""
        assert PostgresServerConfig.START_TIMEOUT_S_MIN == 0.1
        assert PostgresServerConfig.START_TIMEOUT_S_MAX == 300.0

    def test_full_valid_construction(self) -> None:
        """Check that every field given is kept, and that an integer timeout becomes a float."""
        config = PostgresServerConfig(database="db", user="me", start_timeout_s=5)
        assert config.database == "db"
        assert config.user == "me"
        assert config.start_timeout_s == 5.0

    @pytest.mark.parametrize("name", ["database", "user", "start_timeout_s"])
    def test_none_becomes_the_default(self, name: str) -> None:
        """Check that a ``None`` field takes its default, so a caller can leave a setting unset.

        Args:
            name (str): The field set to ``None``.
        """
        config = PostgresServerConfig.model_validate({name: None})
        assert getattr(config, name) == getattr(PostgresServerConfig(), name)

    @pytest.mark.parametrize(
        ("name", "value", "error"),
        [
            ("database", 5, SEPostgresServerConfigInvalidDatabase),
            ("database", "", SEPostgresServerConfigInvalidDatabase),
            ("database", "   ", SEPostgresServerConfigInvalidDatabase),
            ("user", 5, SEPostgresServerConfigInvalidUser),
            ("user", "", SEPostgresServerConfigInvalidUser),
            ("user", "   ", SEPostgresServerConfigInvalidUser),
            ("start_timeout_s", "5", SEPostgresServerConfigInvalidStartTimeoutS),
            ("start_timeout_s", True, SEPostgresServerConfigInvalidStartTimeoutS),
            ("start_timeout_s", 0.05, SEPostgresServerConfigInvalidStartTimeoutS),
            ("start_timeout_s", 300.5, SEPostgresServerConfigInvalidStartTimeoutS),
        ],
    )
    def test_rejects_bad_values(self, name: str, value: JsonValue, error: Type[Exception]) -> None:
        """Check that a wrong type, a blank text or an out-of-range value raises its field's exception.

        Args:
            name (str): The field given a bad value.
            value (JsonValue): The bad value.
            error (Type[Exception]): The exception the field raises.
        """
        data: Dict[str, JsonValue] = {name: value}
        with pytest.raises(error):
            PostgresServerConfig.model_validate(data)

    def test_rejects_unknown_keys(self) -> None:
        """Check that an unknown key is refused, so that a misspelt setting is never ignored."""
        with pytest.raises(ValidationError):
            PostgresServerConfig.model_validate({"unknown": 1})

    def test_round_trip(self) -> None:
        """Check that the configuration is the same after a dump to a dictionary and to JSON, and a load back."""
        config = PostgresServerConfig(database="db", user="me", start_timeout_s=2.5)
        assert PostgresServerConfig.model_validate(config.model_dump()) == config
        assert PostgresServerConfig.model_validate_json(config.model_dump_json()) == config

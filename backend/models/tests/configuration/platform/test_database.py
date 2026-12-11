from __future__ import annotations

from typing import Dict, Type

import pytest
from pydantic import JsonValue, ValidationError

from erp_models.configuration.platform.database import DatabaseConfig
from erp_models.configuration.platform.exceptions import (
    SEDatabaseConfigInvalidConnectTimeoutS,
    SEDatabaseConfigInvalidHost,
    SEDatabaseConfigInvalidLoaderUser,
    SEDatabaseConfigInvalidName,
    SEDatabaseConfigInvalidOwnerPasswordKey,
    SEDatabaseConfigInvalidOwnerUser,
    SEDatabaseConfigInvalidPoolSize,
    SEDatabaseConfigInvalidPoolTimeoutS,
    SEDatabaseConfigInvalidPort,
    SEDatabaseConfigInvalidServicePasswordKey,
    SEDatabaseConfigInvalidServiceUser,
    SEInvalidDatabaseConfigException,
)


class TestDatabaseConfig:
    """The tests of ``DatabaseConfig``."""

    def test_defaults(self) -> None:
        """Check that every field has its documented default, from ``localhost`` to the timeouts of 10 seconds."""
        config = DatabaseConfig()
        assert config.host == "localhost"
        assert config.port == 5432
        assert config.name == "devops"
        assert config.owner_user == "devops-owner"
        assert config.service_user == "devops-service"
        assert config.loader_user == "devops-loader"
        assert config.owner_password_key == "database/owner-password"
        assert config.service_password_key == "database/service-password"
        assert config.pool_size == 10
        assert config.pool_timeout_s == 10
        assert config.connect_timeout_s == 10

    def test_the_model_is_strict_frozen_and_validates_its_defaults(self) -> None:
        """Check that the model forbids extra keys, validates its defaults and is frozen."""
        assert DatabaseConfig.model_config["extra"] == "forbid"
        assert DatabaseConfig.model_config["validate_default"] is True
        assert DatabaseConfig.model_config["frozen"] is True

    def test_full_valid_construction(self) -> None:
        """Check that every field is kept when all of them are given valid values."""
        config = DatabaseConfig(
            host="db.internal",
            port=6432,
            name="erp",
            owner_user="erp-owner",
            service_user="erp-service",
            loader_user="erp-loader",
            owner_password_key="db/owner",
            service_password_key="db/service",
            pool_size=20,
            pool_timeout_s=30,
            connect_timeout_s=5,
        )
        assert config.host == "db.internal"
        assert config.port == 6432
        assert config.name == "erp"
        assert config.owner_user == "erp-owner"
        assert config.service_user == "erp-service"
        assert config.loader_user == "erp-loader"
        assert config.owner_password_key == "db/owner"
        assert config.service_password_key == "db/service"
        assert config.pool_size == 20
        assert config.pool_timeout_s == 30
        assert config.connect_timeout_s == 5

    @pytest.mark.parametrize("name", list(DatabaseConfig.model_fields))
    def test_none_becomes_the_default(self, name: str) -> None:
        """Check that giving ``None`` for a field gives its default.

        Args:
            name (str): The name of the field.
        """
        values: Dict[str, JsonValue] = {name: None}
        assert getattr(DatabaseConfig(**values), name) == getattr(DatabaseConfig(), name)

    @pytest.mark.parametrize("name", ["host", "name", "owner_user", "service_user", "loader_user"])
    def test_a_text_is_stripped(self, name: str) -> None:
        """Check that the spaces and line breaks around a text field are removed.

        Args:
            name (str): The name of the field.
        """
        values: Dict[str, JsonValue] = {name: "  value \n"}
        assert getattr(DatabaseConfig(**values), name) == "value"

    @pytest.mark.parametrize(
        ("name", "value"),
        [("port", "5433"), ("pool_size", "20"), ("pool_timeout_s", "30"), ("connect_timeout_s", "7")],
    )
    def test_whole_number_text_is_accepted_for_the_numbers(self, name: str, value: str) -> None:
        """Check that a whole number written as text is read as a number.

        Args:
            name (str): The name of the field.
            value (str): The number as text.
        """
        values: Dict[str, JsonValue] = {name: value}
        assert getattr(DatabaseConfig(**values), name) == int(value)

    @pytest.mark.parametrize(
        ("name", "value"),
        [
            ("port", 1),
            ("port", 65535),
            ("pool_size", 1),
            ("pool_size", 100),
            ("pool_timeout_s", 1),
            ("pool_timeout_s", 300),
            ("connect_timeout_s", 1),
            ("connect_timeout_s", 300),
        ],
    )
    def test_a_number_on_its_bound_is_accepted(self, name: str, value: int) -> None:
        """Check that the lowest and highest allowed number of each numeric field is accepted.

        Args:
            name (str): The name of the field.
            value (int): The number on its bound.
        """
        values: Dict[str, JsonValue] = {name: value}
        assert getattr(DatabaseConfig(**values), name) == value

    @pytest.mark.parametrize(
        ("name", "value", "error"),
        [
            ("host", "", SEDatabaseConfigInvalidHost),
            ("host", "   ", SEDatabaseConfigInvalidHost),
            ("host", 12, SEDatabaseConfigInvalidHost),
            ("host", True, SEDatabaseConfigInvalidHost),
            ("port", 0, SEDatabaseConfigInvalidPort),
            ("port", 65536, SEDatabaseConfigInvalidPort),
            ("port", True, SEDatabaseConfigInvalidPort),
            ("port", 54.5, SEDatabaseConfigInvalidPort),
            ("port", "db", SEDatabaseConfigInvalidPort),
            ("port", "", SEDatabaseConfigInvalidPort),
            ("name", "", SEDatabaseConfigInvalidName),
            ("name", 12, SEDatabaseConfigInvalidName),
            ("owner_user", "  ", SEDatabaseConfigInvalidOwnerUser),
            ("owner_user", ["a"], SEDatabaseConfigInvalidOwnerUser),
            ("service_user", "", SEDatabaseConfigInvalidServiceUser),
            ("service_user", 3, SEDatabaseConfigInvalidServiceUser),
            ("loader_user", "", SEDatabaseConfigInvalidLoaderUser),
            ("loader_user", True, SEDatabaseConfigInvalidLoaderUser),
            ("owner_password_key", "", SEDatabaseConfigInvalidOwnerPasswordKey),
            ("owner_password_key", 5, SEDatabaseConfigInvalidOwnerPasswordKey),
            ("service_password_key", "   ", SEDatabaseConfigInvalidServicePasswordKey),
            ("service_password_key", 5, SEDatabaseConfigInvalidServicePasswordKey),
            ("pool_size", 0, SEDatabaseConfigInvalidPoolSize),
            ("pool_size", 101, SEDatabaseConfigInvalidPoolSize),
            ("pool_size", True, SEDatabaseConfigInvalidPoolSize),
            ("pool_size", 1.5, SEDatabaseConfigInvalidPoolSize),
            ("pool_size", "many", SEDatabaseConfigInvalidPoolSize),
            ("pool_timeout_s", 0, SEDatabaseConfigInvalidPoolTimeoutS),
            ("pool_timeout_s", 301, SEDatabaseConfigInvalidPoolTimeoutS),
            ("pool_timeout_s", True, SEDatabaseConfigInvalidPoolTimeoutS),
            ("pool_timeout_s", "soon", SEDatabaseConfigInvalidPoolTimeoutS),
            ("connect_timeout_s", 0, SEDatabaseConfigInvalidConnectTimeoutS),
            ("connect_timeout_s", 301, SEDatabaseConfigInvalidConnectTimeoutS),
            ("connect_timeout_s", False, SEDatabaseConfigInvalidConnectTimeoutS),
            ("connect_timeout_s", 2.5, SEDatabaseConfigInvalidConnectTimeoutS),
        ],
    )
    def test_rejects_bad_values(self, name: str, value: JsonValue, error: Type[Exception]) -> None:
        """Check that a bad value raises the exception of its field, which belongs to the family of the model.

        Args:
            name (str): The name of the field.
            value (JsonValue): The bad value.
            error (Type[Exception]): The exception expected.
        """
        values: Dict[str, JsonValue] = {name: value}
        with pytest.raises(error) as raised:
            DatabaseConfig(**values)
        assert isinstance(raised.value, SEInvalidDatabaseConfigException)

    @pytest.mark.parametrize(
        "error",
        [
            SEDatabaseConfigInvalidConnectTimeoutS,
            SEDatabaseConfigInvalidHost,
            SEDatabaseConfigInvalidLoaderUser,
            SEDatabaseConfigInvalidName,
            SEDatabaseConfigInvalidOwnerPasswordKey,
            SEDatabaseConfigInvalidOwnerUser,
            SEDatabaseConfigInvalidPoolSize,
            SEDatabaseConfigInvalidPoolTimeoutS,
            SEDatabaseConfigInvalidPort,
            SEDatabaseConfigInvalidServicePasswordKey,
            SEDatabaseConfigInvalidServiceUser,
        ],
    )
    def test_the_field_exceptions_subclass_the_base(self, error: Type[Exception]) -> None:
        """Check that each field exception is a subclass of the model base exception.

        Args:
            error (Type[Exception]): The exception expected.
        """
        assert issubclass(error, SEInvalidDatabaseConfigException)

    def test_rejects_unknown_keys(self) -> None:
        """Check that an unknown key is refused."""
        values: Dict[str, JsonValue] = {"unknown": 1}
        with pytest.raises(ValidationError):
            DatabaseConfig(**values)

    def test_assigning_an_attribute_is_refused(self) -> None:
        """Check that assigning an attribute of the frozen configuration raises a validation error."""
        config = DatabaseConfig()
        with pytest.raises(ValidationError):
            config.port = 1  # type: ignore[misc]

    def test_round_trip(self) -> None:
        """Check that the configuration is rebuilt equal from its dictionary and from its JSON."""
        config = DatabaseConfig(host="db", port=6432, pool_size=3)
        assert DatabaseConfig.model_validate(config.model_dump()) == config
        assert DatabaseConfig.model_validate_json(config.model_dump_json()) == config

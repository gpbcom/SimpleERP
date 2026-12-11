from __future__ import annotations

# Standard library imports
from typing import ClassVar, Optional

# Third-party imports
from pydantic import BaseModel, ConfigDict, Field, JsonValue, field_validator

# First-party imports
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
)


class DatabaseConfig(BaseModel):
    """Where the PostgreSQL database is, who connects to it and how many connections are kept (D593).

    Attributes:
        PORT_MIN (int): The smallest port.
        PORT_MAX (int): The largest port.
        POOL_SIZE_MIN (int): The smallest pool size.
        POOL_SIZE_MAX (int): The largest pool size.
        POOL_TIMEOUT_S_MIN (int): The smallest pool timeout s.
        POOL_TIMEOUT_S_MAX (int): The largest pool timeout s.
        CONNECT_TIMEOUT_S_MIN (int): The smallest connect timeout s.
        CONNECT_TIMEOUT_S_MAX (int): The largest connect timeout s.
        model_config (ConfigDict): Unknown keys are refused, defaults are validated and the model is frozen.
        host (str): The host of the database server.
        port (int): The port of the database server.
        name (str): The name of the database.
        owner_user (str): The user that owns the schema and applies the migrations.
        service_user (str): The user the service runs its queries as.
        loader_user (str): The user that loads the data.
        owner_password_key (str): The secret store entry holding the owner password.
        service_password_key (str): The secret store entry holding the service password.
        pool_size (int): The connections kept in the pool.
        pool_timeout_s (int): The seconds to wait for a pooled connection.
        connect_timeout_s (int): The seconds to wait for a new connection.

    Notes:
        - **No password is a field**: each ``*_password_key`` names a file of the secrets folder.
        - Whole-number text is accepted for the numbers, since the environment gives text.
    """

    PORT_MIN: ClassVar[int] = 1
    PORT_MAX: ClassVar[int] = 65535
    POOL_SIZE_MIN: ClassVar[int] = 1
    POOL_SIZE_MAX: ClassVar[int] = 100
    POOL_TIMEOUT_S_MIN: ClassVar[int] = 1
    POOL_TIMEOUT_S_MAX: ClassVar[int] = 300
    CONNECT_TIMEOUT_S_MIN: ClassVar[int] = 1
    CONNECT_TIMEOUT_S_MAX: ClassVar[int] = 300

    model_config = ConfigDict(extra="forbid", validate_default=True, frozen=True)

    host: str = Field(default="localhost", description="The host of the database server.")
    port: int = Field(default=5432, description="The port of the database server.")
    name: str = Field(default="devops", description="The name of the database.")
    owner_user: str = Field(default="devops-owner", description="The user that owns the schema.")
    service_user: str = Field(default="devops-service", description="The user the service runs its queries as.")
    loader_user: str = Field(default="devops-loader", description="The user that loads the data.")
    owner_password_key: str = Field(
        default="database/owner-password", description="The secret store entry of the owner password."
    )
    service_password_key: str = Field(
        default="database/service-password", description="The secret store entry of the service password."
    )
    pool_size: int = Field(default=10, description="The connections kept in the pool.")
    pool_timeout_s: int = Field(default=10, description="The seconds to wait for a pooled connection.")
    connect_timeout_s: int = Field(default=10, description="The seconds to wait for a new connection.")

    @field_validator("host", mode="before")
    def validate_host(cls, value: JsonValue) -> JsonValue:
        """Validate ``host``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The stripped text, or the default when it is ``None``.

        Raises:
            SEDatabaseConfigInvalidHost: When it is not a non-empty text.
        """
        if value is None:
            return cls.model_fields["host"].get_default(call_default_factory=True)
        if not isinstance(value, str) or not value.strip():
            raise SEDatabaseConfigInvalidHost(
                f"Invalid host: {value!r}. "  # noqa: E501
                "Must be a non-empty text."
            )
        return value.strip()

    @field_validator("port", mode="before")
    def validate_port(cls, value: JsonValue) -> JsonValue:
        """Validate ``port``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The integer, or the default when it is ``None``.

        Raises:
            SEDatabaseConfigInvalidPort: When it is not a whole number in the bounds.
        """
        if value is None:
            return cls.model_fields["port"].get_default(call_default_factory=True)
        number = cls._whole_number(value)
        if number is None or not cls.PORT_MIN <= number <= cls.PORT_MAX:
            raise SEDatabaseConfigInvalidPort(
                f"Invalid port: {value!r}. "  # noqa: E501
                f"Must be in [{cls.PORT_MIN}, {cls.PORT_MAX}]."
            )
        return number

    @field_validator("name", mode="before")
    def validate_name(cls, value: JsonValue) -> JsonValue:
        """Validate ``name``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The stripped text, or the default when it is ``None``.

        Raises:
            SEDatabaseConfigInvalidName: When it is not a non-empty text.
        """
        if value is None:
            return cls.model_fields["name"].get_default(call_default_factory=True)
        if not isinstance(value, str) or not value.strip():
            raise SEDatabaseConfigInvalidName(
                f"Invalid name: {value!r}. "  # noqa: E501
                "Must be a non-empty text."
            )
        return value.strip()

    @field_validator("owner_user", mode="before")
    def validate_owner_user(cls, value: JsonValue) -> JsonValue:
        """Validate ``owner_user``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The stripped text, or the default when it is ``None``.

        Raises:
            SEDatabaseConfigInvalidOwnerUser: When it is not a non-empty text.
        """
        if value is None:
            return cls.model_fields["owner_user"].get_default(call_default_factory=True)
        if not isinstance(value, str) or not value.strip():
            raise SEDatabaseConfigInvalidOwnerUser(
                f"Invalid owner_user: {value!r}. "  # noqa: E501
                "Must be a non-empty text."
            )
        return value.strip()

    @field_validator("service_user", mode="before")
    def validate_service_user(cls, value: JsonValue) -> JsonValue:
        """Validate ``service_user``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The stripped text, or the default when it is ``None``.

        Raises:
            SEDatabaseConfigInvalidServiceUser: When it is not a non-empty text.
        """
        if value is None:
            return cls.model_fields["service_user"].get_default(call_default_factory=True)
        if not isinstance(value, str) or not value.strip():
            raise SEDatabaseConfigInvalidServiceUser(
                f"Invalid service_user: {value!r}. "  # noqa: E501
                "Must be a non-empty text."
            )
        return value.strip()

    @field_validator("loader_user", mode="before")
    def validate_loader_user(cls, value: JsonValue) -> JsonValue:
        """Validate ``loader_user``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The stripped text, or the default when it is ``None``.

        Raises:
            SEDatabaseConfigInvalidLoaderUser: When it is not a non-empty text.
        """
        if value is None:
            return cls.model_fields["loader_user"].get_default(call_default_factory=True)
        if not isinstance(value, str) or not value.strip():
            raise SEDatabaseConfigInvalidLoaderUser(
                f"Invalid loader_user: {value!r}. "  # noqa: E501
                "Must be a non-empty text."
            )
        return value.strip()

    @field_validator("owner_password_key", mode="before")
    def validate_owner_password_key(cls, value: JsonValue) -> JsonValue:
        """Validate ``owner_password_key``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The stripped text, or the default when it is ``None``.

        Raises:
            SEDatabaseConfigInvalidOwnerPasswordKey: When it is not a non-empty text.
        """
        if value is None:
            return cls.model_fields["owner_password_key"].get_default(call_default_factory=True)
        if not isinstance(value, str) or not value.strip():
            raise SEDatabaseConfigInvalidOwnerPasswordKey(
                f"Invalid owner_password_key: {value!r}. "  # noqa: E501
                "Must be a non-empty text."
            )
        return value.strip()

    @field_validator("service_password_key", mode="before")
    def validate_service_password_key(cls, value: JsonValue) -> JsonValue:
        """Validate ``service_password_key``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The stripped text, or the default when it is ``None``.

        Raises:
            SEDatabaseConfigInvalidServicePasswordKey: When it is not a non-empty text.
        """
        if value is None:
            return cls.model_fields["service_password_key"].get_default(call_default_factory=True)
        if not isinstance(value, str) or not value.strip():
            raise SEDatabaseConfigInvalidServicePasswordKey(
                f"Invalid service_password_key: {value!r}. "  # noqa: E501
                "Must be a non-empty text."
            )
        return value.strip()

    @field_validator("pool_size", mode="before")
    def validate_pool_size(cls, value: JsonValue) -> JsonValue:
        """Validate ``pool_size``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The integer, or the default when it is ``None``.

        Raises:
            SEDatabaseConfigInvalidPoolSize: When it is not a whole number in the bounds.
        """
        if value is None:
            return cls.model_fields["pool_size"].get_default(call_default_factory=True)
        number = cls._whole_number(value)
        if number is None or not cls.POOL_SIZE_MIN <= number <= cls.POOL_SIZE_MAX:
            raise SEDatabaseConfigInvalidPoolSize(
                f"Invalid pool_size: {value!r}. "  # noqa: E501
                f"Must be in [{cls.POOL_SIZE_MIN}, {cls.POOL_SIZE_MAX}]."
            )
        return number

    @field_validator("pool_timeout_s", mode="before")
    def validate_pool_timeout_s(cls, value: JsonValue) -> JsonValue:
        """Validate ``pool_timeout_s``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The integer, or the default when it is ``None``.

        Raises:
            SEDatabaseConfigInvalidPoolTimeoutS: When it is not a whole number in the bounds.
        """
        if value is None:
            return cls.model_fields["pool_timeout_s"].get_default(call_default_factory=True)
        number = cls._whole_number(value)
        if number is None or not cls.POOL_TIMEOUT_S_MIN <= number <= cls.POOL_TIMEOUT_S_MAX:
            raise SEDatabaseConfigInvalidPoolTimeoutS(
                f"Invalid pool_timeout_s: {value!r}. "  # noqa: E501
                f"Must be in [{cls.POOL_TIMEOUT_S_MIN}, {cls.POOL_TIMEOUT_S_MAX}]."
            )
        return number

    @field_validator("connect_timeout_s", mode="before")
    def validate_connect_timeout_s(cls, value: JsonValue) -> JsonValue:
        """Validate ``connect_timeout_s``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The integer, or the default when it is ``None``.

        Raises:
            SEDatabaseConfigInvalidConnectTimeoutS: When it is not a whole number in the bounds.
        """
        if value is None:
            return cls.model_fields["connect_timeout_s"].get_default(call_default_factory=True)
        number = cls._whole_number(value)
        if number is None or not cls.CONNECT_TIMEOUT_S_MIN <= number <= cls.CONNECT_TIMEOUT_S_MAX:
            raise SEDatabaseConfigInvalidConnectTimeoutS(
                f"Invalid connect_timeout_s: {value!r}. "  # noqa: E501
                f"Must be in [{cls.CONNECT_TIMEOUT_S_MIN}, {cls.CONNECT_TIMEOUT_S_MAX}]."
            )
        return number

    ############################
    # Internal Helpers Methods #
    ############################

    @classmethod
    def _whole_number(cls, value: JsonValue) -> Optional[int]:
        """Read a whole number from an integer or from whole-number text.

        Args:
            value (JsonValue): The raw input.

        Returns:
            Optional[int]: The number, or ``None`` when the input is a boolean, a fraction or not a number.
        """
        if isinstance(value, bool):
            return None
        if isinstance(value, int):
            return value
        if isinstance(value, str) and value.strip().isdigit():
            return int(value.strip())
        return None

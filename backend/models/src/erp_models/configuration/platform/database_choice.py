from __future__ import annotations

# Standard library imports
from typing import Optional

# Third-party imports
from pydantic import BaseModel, ConfigDict, Field, JsonValue, field_validator

# First-party imports
from erp_models.configuration.platform.exceptions import (
    SEDatabaseChoiceInvalidHost,
    SEDatabaseChoiceInvalidName,
)


class DatabaseChoice(BaseModel):
    """The database a service uses, named in ``conf/databases.yaml`` of the common storage library (D601).

    Attributes:
        model_config (ConfigDict): Unknown keys are refused, defaults are validated and the model is frozen.
        name (str): The name of the database, a key of ``conf/databases.yaml``.
        host (Optional[str]): The host that replaces the one of ``conf/databases.yaml``, set from the environment.

    Notes:
        - The settings of the database are a ``DatabaseConfig``, built from the library's file and this choice.
    """

    model_config = ConfigDict(extra="forbid", validate_default=True, frozen=True)

    name: str = Field(
        default="devops", description="The name of the database, a key of conf/databases.yaml of common-storage-lib."
    )
    host: Optional[str] = Field(
        default=None, description="The host that replaces the one of conf/databases.yaml, set from the environment."
    )

    @field_validator("name", mode="before")
    def validate_name(cls, value: JsonValue) -> JsonValue:
        """Validate ``name``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The stripped text, or the default when it is ``None``.

        Raises:
            SEDatabaseChoiceInvalidName: When it is not a non-empty text.
        """
        if value is None:
            return cls.model_fields["name"].get_default(call_default_factory=True)
        if not isinstance(value, str) or not value.strip():
            raise SEDatabaseChoiceInvalidName(
                f"Invalid name: {value!r}. "  # noqa: E501
                "Must be a non-empty text."
            )
        return value.strip()

    @field_validator("host", mode="before")
    def validate_host(cls, value: JsonValue) -> JsonValue:
        """Validate ``host``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The stripped text, or ``None`` when it is ``None``.

        Raises:
            SEDatabaseChoiceInvalidHost: When it is not a non-empty text.
        """
        if value is None:
            return None
        if not isinstance(value, str) or not value.strip():
            raise SEDatabaseChoiceInvalidHost(
                f"Invalid host: {value!r}. "  # noqa: E501
                "Must be a non-empty text."
            )
        return value.strip()

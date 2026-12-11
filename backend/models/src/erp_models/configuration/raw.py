from __future__ import annotations

# Standard library imports
from typing import Dict

# Third-party imports
from pydantic import ConfigDict, Field, JsonValue, RootModel, field_validator

# First-party imports
from erp_models.configuration.exceptions.raw_configuration_exceptions import SERawConfigurationInvalidRoot


class RawConfiguration(RootModel[Dict[str, JsonValue]]):
    """The raw configuration before validation.

    Attributes:
        root (Dict[str, JsonValue]): The document, a mapping with text keys.
    """

    model_config = ConfigDict(frozen=True)

    root: Dict[str, JsonValue] = Field(default_factory=dict, description="The document, a mapping with text keys.")

    @field_validator("root", mode="before")
    def validate_root(cls, value: JsonValue) -> JsonValue:
        """Validate ``root``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The mapping, or an empty one for ``None``.

        Raises:
            SERawConfigurationInvalidRoot: When it is not a mapping with text keys.
        """
        if value is None:
            return {}
        if not isinstance(value, dict) or not all(isinstance(key, str) for key in value):
            raise SERawConfigurationInvalidRoot(
                f"Invalid root: {type(value).__name__}. "  # noqa: E501
                "Must be a mapping with text keys."
            )
        return value

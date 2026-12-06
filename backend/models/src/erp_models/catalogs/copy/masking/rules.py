from __future__ import annotations

# Standard library imports
import re
from typing import List

# Third-party imports
from pydantic import BaseModel, ConfigDict, Field, JsonValue, field_validator

# First-party imports
from erp_models.catalogs.copy.masking.exceptions import (
    SEMaskingRulesInvalidPersonalDataFields,
    SEMaskingRulesInvalidSecretFields,
    SEMaskingRulesInvalidTextPatterns,
)


class MaskingRules(BaseModel):
    """What is masked in a copy of a company's data (BR-F25-04).

    Attributes:
        model_config (ConfigDict): Unknown keys are refused, defaults are validated and the model is frozen.
        personal_data_fields (List[str]): The names of the fields that hold personal data.
        secret_fields (List[str]): The names of the fields that hold a secret.
        text_patterns (List[str]): The regular expressions of what is masked in free text.

    Notes:
        - Field names are stripped and lower-cased, so that the match is case-insensitive.
        - A pattern that does not compile is refused when the rules are built.
    """

    model_config = ConfigDict(extra="forbid", validate_default=True, frozen=True)

    personal_data_fields: List[str] = Field(
        default_factory=list, description="The names of the fields that hold personal data."
    )
    secret_fields: List[str] = Field(default_factory=list, description="The names of the fields that hold a secret.")
    text_patterns: List[str] = Field(
        default_factory=list, description="The regular expressions of what is masked in free text."
    )

    @field_validator("personal_data_fields", mode="before")
    def validate_personal_data_fields(cls, value: JsonValue) -> JsonValue:
        """Validate ``personal_data_fields``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The stripped, lower-cased names, or the default when it is ``None``.

        Raises:
            SEMaskingRulesInvalidPersonalDataFields: When it is not a list of non-empty texts.
        """
        if value is None:
            return []
        if not isinstance(value, list) or not all(isinstance(item, str) and item.strip() for item in value):
            raise SEMaskingRulesInvalidPersonalDataFields(
                f"Invalid personal_data_fields: {value!r}. "  # noqa: E501
                "Must be a list of non-empty texts."
            )
        return [str(item).strip().lower() for item in value]

    @field_validator("secret_fields", mode="before")
    def validate_secret_fields(cls, value: JsonValue) -> JsonValue:
        """Validate ``secret_fields``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The stripped, lower-cased names, or the default when it is ``None``.

        Raises:
            SEMaskingRulesInvalidSecretFields: When it is not a list of non-empty texts.
        """
        if value is None:
            return []
        if not isinstance(value, list) or not all(isinstance(item, str) and item.strip() for item in value):
            raise SEMaskingRulesInvalidSecretFields(
                f"Invalid secret_fields: {value!r}. "  # noqa: E501
                "Must be a list of non-empty texts."
            )
        return [str(item).strip().lower() for item in value]

    @field_validator("text_patterns", mode="before")
    def validate_text_patterns(cls, value: JsonValue) -> JsonValue:
        """Validate ``text_patterns``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The patterns, or the default when it is ``None``.

        Raises:
            SEMaskingRulesInvalidTextPatterns: When it is not a list of valid regular expressions.
        """
        if value is None:
            return []
        if not isinstance(value, list) or not all(isinstance(item, str) and item for item in value):
            raise SEMaskingRulesInvalidTextPatterns(
                f"Invalid text_patterns: {value!r}. "  # noqa: E501
                "Must be a list of non-empty texts."
            )
        for item in value:
            try:
                re.compile(str(item))
            except re.error as error:
                raise SEMaskingRulesInvalidTextPatterns(
                    "Invalid text_patterns. "  # noqa: E501
                    "Each one must be a valid regular expression."
                ) from error
        return value

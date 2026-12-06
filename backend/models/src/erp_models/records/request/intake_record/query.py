from __future__ import annotations

# Third-party imports
from pydantic import BaseModel, ConfigDict, Field, JsonValue, field_validator

# First-party imports
from erp_models.records.request.intake_record.exceptions import SEIntakeRecordQueryInvalidRecentlyChangedFirst


class IntakeRecordQuery(BaseModel):
    """What ``IntakeRecordRepository.list`` asks: how the records are ordered.

    Attributes:
        model_config (ConfigDict): Unknown keys are refused and the model is frozen.
        recently_changed_first (bool): Whether the most recently changed records come first.
    """

    model_config = ConfigDict(extra="forbid", frozen=True)

    recently_changed_first: bool = Field(
        default=False, description="Whether the most recently changed records come first."
    )

    ##############
    # Validators #
    ##############

    @field_validator("recently_changed_first", mode="before")
    def validate_recently_changed_first(cls, value: JsonValue) -> JsonValue:
        """Validate ``recently_changed_first``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The flag, or its default for ``None``.

        Raises:
            SEIntakeRecordQueryInvalidRecentlyChangedFirst: When it is not a boolean.
        """
        if value is None:
            return cls.model_fields["recently_changed_first"].get_default(call_default_factory=True)
        if not isinstance(value, bool):
            raise SEIntakeRecordQueryInvalidRecentlyChangedFirst(
                f"Invalid recently_changed_first: {value!r}. "  # noqa: E501
                "Must be a boolean."
            )
        return value

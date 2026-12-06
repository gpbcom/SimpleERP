from __future__ import annotations

# Standard library imports
from typing import ClassVar, List, Optional

# Third-party imports
from pydantic import BaseModel, ConfigDict, Field, JsonValue, field_validator

# First-party imports
from erp_models.schema.responses.agent.kind_quality.exceptions import (
    SEKindQualityInvalidFigures,
    SEKindQualityInvalidKind,
    SEKindQualityInvalidMessage,
    SEKindQualityInvalidRunCount,
)
from erp_models.schema.responses.agent.kpi_figure.kpi_figure import KpiFigure


class KindQuality(BaseModel):
    """The key figures of one kind of request, such as a bug or a feature (UC-F25-19).

    Attributes:
        RUN_COUNT_MIN (int): The smallest run count.
        kind (str): The kind of request.
        run_count (int): How many runs the figures rest on.
        figures (List[KpiFigure]): The key figures of this kind.
        message (Optional[str]): Why the figures are not reliable, such as ``Not enough runs``, or ``None``.
    """

    RUN_COUNT_MIN: ClassVar[int] = 0

    model_config = ConfigDict(extra="forbid")

    kind: str = Field(description="The kind of request.")
    run_count: int = Field(default=0, description="How many runs the figures rest on.")
    figures: List[KpiFigure] = Field(default_factory=list, description="The key figures of this kind.")
    message: Optional[str] = Field(
        default=None, description="Why the figures are not reliable, such as 'Not enough runs'."
    )

    ##############
    # Validators #
    ##############

    @field_validator("kind", mode="before")
    def validate_kind(cls, value: JsonValue) -> JsonValue:
        """Validate ``kind``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The stripped kind.

        Raises:
            SEKindQualityInvalidKind: When it is not a non-empty text.
        """
        if not isinstance(value, str) or not value.strip():
            raise SEKindQualityInvalidKind(
                f"Invalid kind: {value!r}. "  # noqa: E501
                "Must be a non-empty text."
            )
        return value.strip()

    @field_validator("run_count", mode="before")
    def validate_run_count(cls, value: JsonValue) -> JsonValue:
        """Validate ``run_count``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The count, or the default for ``None``.

        Raises:
            SEKindQualityInvalidRunCount: When it is not an integer of ``RUN_COUNT_MIN`` or more.
        """
        if value is None:
            return cls.model_fields["run_count"].get_default(call_default_factory=True)
        if isinstance(value, bool) or not isinstance(value, int) or value < cls.RUN_COUNT_MIN:
            raise SEKindQualityInvalidRunCount(
                f"Invalid run_count: {value!r}. "  # noqa: E501
                f"Must be an integer of {cls.RUN_COUNT_MIN} or more."
            )
        return value

    @field_validator("figures", mode="before")
    def validate_figures(cls, value: JsonValue) -> JsonValue:
        """Validate ``figures``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The figures, or an empty list for ``None``.

        Raises:
            SEKindQualityInvalidFigures: When it is not a list.
        """
        if value is None:
            return []
        if not isinstance(value, list):
            raise SEKindQualityInvalidFigures(
                f"Invalid figures: {value!r}. "  # noqa: E501
                "Must be a list of key figures."
            )
        return value

    @field_validator("message", mode="before")
    def validate_message(cls, value: JsonValue) -> JsonValue:
        """Validate ``message``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The stripped message, or ``None``.

        Raises:
            SEKindQualityInvalidMessage: When it is not a non-empty text.
        """
        if value is None:
            return None
        if not isinstance(value, str) or not value.strip():
            raise SEKindQualityInvalidMessage(
                f"Invalid message: {value!r}. "  # noqa: E501
                "Must be a non-empty text."
            )
        return value.strip()

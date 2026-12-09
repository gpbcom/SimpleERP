from __future__ import annotations

# Standard library imports
from datetime import datetime
from typing import List, Optional, Union

# Third-party imports
from pydantic import BaseModel, ConfigDict, Field, JsonValue, field_validator

# First-party imports
from erp_models.schema.responses.agent.quality.exceptions import (
    SEQualitySummaryInvalidEnough,
    SEQualitySummaryInvalidFigures,
    SEQualitySummaryInvalidKinds,
    SEQualitySummaryInvalidMessage,
    SEQualitySummaryInvalidPeriodFrom,
    SEQualitySummaryInvalidPeriodTo,
)
from erp_models.schema.responses.agent.quality.kind import KindQuality
from erp_models.schema.responses.agent.quality.kpi_figure import KpiFigure
from erp_models.schema.responses.agent.quality.report import QualityReport


class QualitySummary(BaseModel):
    """The quality of the agents' work over a period, as an endpoint returns it.

    Attributes:
        period_from (datetime): The start of the period, serialised as ``from``.
        period_to (datetime): The end of the period, serialised as ``to``.
        figures (List[KpiFigure]): The key figures over every kind.
        kinds (List[KindQuality]): The key figures of each kind.
        enough (bool): Whether the period holds enough runs.
        message (Optional[str]): A note on the figures, when there is one.
    """

    model_config = ConfigDict(
        extra="forbid",
        frozen=True,
        validate_by_name=True,
        validate_by_alias=True,
        serialize_by_alias=True,
    )

    period_from: datetime = Field(alias="from", description="The start of the period.")
    period_to: datetime = Field(alias="to", description="The end of the period.")
    figures: List[KpiFigure] = Field(default_factory=list, description="The key figures over every kind.")
    kinds: List[KindQuality] = Field(default_factory=list, description="The key figures of each kind.")
    enough: bool = Field(default=False, description="Whether the period holds enough runs.")
    message: Optional[str] = Field(default=None, description="A note on the figures, when there is one.")

    ##############
    # Validators #
    ##############

    @field_validator("period_from", mode="before")
    def validate_period_from(cls, value: JsonValue) -> Union[JsonValue, datetime]:
        """Validate ``period_from``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The datetime.

        Raises:
            SEQualitySummaryInvalidPeriodFrom: When it is not a datetime or an ISO 8601 text.
        """
        if isinstance(value, datetime):
            return value
        if isinstance(value, str):
            try:
                return datetime.fromisoformat(value.strip())
            except ValueError as error:
                raise SEQualitySummaryInvalidPeriodFrom(
                    f"Invalid from: {value!r}. "  # noqa: E501
                    "Must be an ISO 8601 text."
                ) from error
        raise SEQualitySummaryInvalidPeriodFrom(
            f"Invalid from: {value!r}. "  # noqa: E501
            "Must be a datetime or an ISO 8601 text."
        )

    @field_validator("period_to", mode="before")
    def validate_period_to(cls, value: JsonValue) -> Union[JsonValue, datetime]:
        """Validate ``period_to``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The datetime.

        Raises:
            SEQualitySummaryInvalidPeriodTo: When it is not a datetime or an ISO 8601 text.
        """
        if isinstance(value, datetime):
            return value
        if isinstance(value, str):
            try:
                return datetime.fromisoformat(value.strip())
            except ValueError as error:
                raise SEQualitySummaryInvalidPeriodTo(
                    f"Invalid to: {value!r}. "  # noqa: E501
                    "Must be an ISO 8601 text."
                ) from error
        raise SEQualitySummaryInvalidPeriodTo(
            f"Invalid to: {value!r}. "  # noqa: E501
            "Must be a datetime or an ISO 8601 text."
        )

    @field_validator("figures", mode="before")
    def validate_figures(cls, value: JsonValue) -> JsonValue:
        """Validate ``figures``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The list, or an empty one for ``None``.

        Raises:
            SEQualitySummaryInvalidFigures: When it is not a list of key figures.
        """
        if value is None:
            return cls.model_fields["figures"].get_default(call_default_factory=True)
        if not isinstance(value, list) or not all(isinstance(item, (KpiFigure, dict)) for item in value):
            raise SEQualitySummaryInvalidFigures(
                f"Invalid figures: {value!r}. "  # noqa: E501
                "Must be a list of key figures."
            )
        return value

    @field_validator("kinds", mode="before")
    def validate_kinds(cls, value: JsonValue) -> JsonValue:
        """Validate ``kinds``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The list, or an empty one for ``None``.

        Raises:
            SEQualitySummaryInvalidKinds: When it is not a list of qualities per kind.
        """
        if value is None:
            return cls.model_fields["kinds"].get_default(call_default_factory=True)
        if not isinstance(value, list) or not all(isinstance(item, (KindQuality, dict)) for item in value):
            raise SEQualitySummaryInvalidKinds(
                f"Invalid kinds: {value!r}. "  # noqa: E501
                "Must be a list of qualities per kind."
            )
        return value

    @field_validator("enough", mode="before")
    def validate_enough(cls, value: JsonValue) -> JsonValue:
        """Validate ``enough``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The flag, or the default for ``None``.

        Raises:
            SEQualitySummaryInvalidEnough: When it is not a boolean.
        """
        if value is None:
            return cls.model_fields["enough"].get_default(call_default_factory=True)
        if not isinstance(value, bool):
            raise SEQualitySummaryInvalidEnough(
                f"Invalid enough: {value!r}. "  # noqa: E501
                "Must be a boolean."
            )
        return value

    @field_validator("message", mode="before")
    def validate_message(cls, value: JsonValue) -> JsonValue:
        """Validate ``message``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The stripped text, or the default for ``None``.

        Raises:
            SEQualitySummaryInvalidMessage: When it is not a text, or is empty.
        """
        if value is None:
            return cls.model_fields["message"].get_default(call_default_factory=True)
        if not isinstance(value, str) or not value.strip():
            raise SEQualitySummaryInvalidMessage(
                f"Invalid message: {value!r}. "  # noqa: E501
                "Must be a non-empty text."
            )
        return value.strip()

    ############################
    # Publicly Exposed Methods #
    ############################

    @classmethod
    def from_report(cls, report: QualityReport) -> QualitySummary:
        """Build the summary of one quality report.

        Args:
            report (QualityReport): The report.

        Returns:
            QualitySummary: The summary, copying the fields of the report.
        """
        return cls(
            **{"from": report.period_from, "to": report.period_to},
            figures=report.overall,
            kinds=report.per_kind,
            enough=report.enough,
            message=report.message,
        )

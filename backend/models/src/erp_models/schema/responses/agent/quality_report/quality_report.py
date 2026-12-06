from __future__ import annotations

# Standard library imports
from datetime import datetime
from typing import ClassVar, List, Optional, Union

# Third-party imports
from pydantic import BaseModel, ConfigDict, Field, JsonValue, field_validator, model_validator

# First-party imports
from erp_models.records.platform.audit_entry.audit_entry import AuditEntry
from erp_models.schema.responses.agent.kind_quality.kind_quality import KindQuality
from erp_models.schema.responses.agent.kpi_figure.kpi_figure import KpiFigure
from erp_models.schema.responses.agent.quality_report.exceptions import (
    SEQualityReportInvalidEnough,
    SEQualityReportInvalidMessage,
    SEQualityReportInvalidOverall,
    SEQualityReportInvalidPeriodFrom,
    SEQualityReportInvalidPeriodTo,
    SEQualityReportInvalidPerKind,
)


class QualityReport(BaseModel):
    """The quality of the agents' work over a period, overall and per kind of request (UC-F25-19).

    Attributes:
        NOT_ENOUGH_MESSAGE (str): The message of a report that rests on too few runs.
        period_from (datetime): The start of the period, timezone-aware.
        period_to (datetime): The end of the period, timezone-aware.
        overall (List[KpiFigure]): The key figures over every kind.
        per_kind (List[KindQuality]): The key figures of each kind.
        enough (bool): Whether the period holds enough runs.
        message (Optional[str]): ``Not enough runs`` when ``enough`` is false.

    Notes:
        - **A report that is not ``enough`` must carry the message ``Not enough runs``**, so that a screen never shows
          a figure as if it were reliable.
    """

    NOT_ENOUGH_MESSAGE: ClassVar[str] = "Not enough runs"

    model_config = ConfigDict(extra="forbid", frozen=True)

    period_from: datetime = Field(description="The start of the period, timezone-aware.")
    period_to: datetime = Field(description="The end of the period, timezone-aware.")
    overall: List[KpiFigure] = Field(default_factory=list, description="The key figures over every kind.")
    per_kind: List[KindQuality] = Field(default_factory=list, description="The key figures of each kind.")
    enough: bool = Field(default=False, description="Whether the period holds enough runs.")
    message: Optional[str] = Field(default=None, description="Not enough runs, when enough is false.")

    ##############
    # Validators #
    ##############

    @field_validator("period_from", mode="before")
    def validate_period_from(cls, value: JsonValue) -> Union[JsonValue, datetime]:
        """Validate ``period_from``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            Union[JsonValue, datetime]: The timezone-aware date.

        Raises:
            SEQualityReportInvalidPeriodFrom: When it is not a timezone-aware date.
        """
        parsed = AuditEntry.aware_date(value)
        if parsed is None:
            raise SEQualityReportInvalidPeriodFrom(
                f"Invalid period_from: {value!r}. "  # noqa: E501
                "Must be a timezone-aware ISO 8601 date."
            )
        return parsed

    @field_validator("period_to", mode="before")
    def validate_period_to(cls, value: JsonValue) -> Union[JsonValue, datetime]:
        """Validate ``period_to``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            Union[JsonValue, datetime]: The timezone-aware date.

        Raises:
            SEQualityReportInvalidPeriodTo: When it is not a timezone-aware date.
        """
        parsed = AuditEntry.aware_date(value)
        if parsed is None:
            raise SEQualityReportInvalidPeriodTo(
                f"Invalid period_to: {value!r}. "  # noqa: E501
                "Must be a timezone-aware ISO 8601 date."
            )
        return parsed

    @field_validator("overall", mode="before")
    def validate_overall(cls, value: JsonValue) -> JsonValue:
        """Validate ``overall``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The list, or an empty one for ``None``.

        Raises:
            SEQualityReportInvalidOverall: When it is not a list.
        """
        if value is None:
            return []
        if not isinstance(value, list):
            raise SEQualityReportInvalidOverall(
                f"Invalid overall: {value!r}. "  # noqa: E501
                "Must be a list of key figures."
            )
        return value

    @field_validator("per_kind", mode="before")
    def validate_per_kind(cls, value: JsonValue) -> JsonValue:
        """Validate ``per_kind``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The list, or an empty one for ``None``.

        Raises:
            SEQualityReportInvalidPerKind: When it is not a list.
        """
        if value is None:
            return []
        if not isinstance(value, list):
            raise SEQualityReportInvalidPerKind(
                f"Invalid per_kind: {value!r}. "  # noqa: E501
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
            SEQualityReportInvalidEnough: When it is not a boolean.
        """
        if value is None:
            return cls.model_fields["enough"].get_default(call_default_factory=True)
        if not isinstance(value, bool):
            raise SEQualityReportInvalidEnough(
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
            JsonValue: The message, or the default for ``None``.

        Raises:
            SEQualityReportInvalidMessage: When it is not a text.
        """
        if value is None:
            return cls.model_fields["message"].get_default(call_default_factory=True)
        if not isinstance(value, str):
            raise SEQualityReportInvalidMessage(
                f"Invalid message: {value!r}. "  # noqa: E501
                "Must be a text."
            )
        return value

    @model_validator(mode="after")
    def validate_period_and_message(self) -> QualityReport:
        """Validate the fields that depend on each other.

        Returns:
            QualityReport: The report itself.

        Raises:
            SEQualityReportInvalidPeriodTo: When the period ends before it starts.
            SEQualityReportInvalidMessage: When the report is not ``enough`` and lacks its message.
        """
        if self.period_to < self.period_from:
            raise SEQualityReportInvalidPeriodTo(
                f"Invalid period_to: {self.period_to!r}. "  # noqa: E501
                "Must not be before period_from."
            )
        if not self.enough and self.message != self.NOT_ENOUGH_MESSAGE:
            raise SEQualityReportInvalidMessage(
                f"Invalid message: {self.message!r}. "  # noqa: E501
                f"Must be {self.NOT_ENOUGH_MESSAGE!r} when enough is false."
            )
        return self

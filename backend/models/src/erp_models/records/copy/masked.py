from __future__ import annotations

# Standard library imports
import re
from datetime import datetime
from typing import ClassVar, Dict, List, Union

# Third-party imports
from pydantic import ConfigDict, Field, JsonValue, field_validator, model_validator

# First-party imports
from erp_models.base.frozen_erp_model import FrozenErpModel
from erp_models.ids.company_id import CompanyId
from erp_models.ids.record_id import RecordId
from erp_models.records.copy.exceptions import (
    SEMaskedCopyContentNotReady,
    SEMaskedCopyInvalidCompanyId,
    SEMaskedCopyInvalidCountry,
    SEMaskedCopyInvalidEvents,
    SEMaskedCopyInvalidLogs,
    SEMaskedCopyInvalidMetrics,
    SEMaskedCopyInvalidRecords,
    SEMaskedCopyInvalidRefreshedAt,
    SEMaskedCopyInvalidRunId,
    SEMaskedCopyInvalidState,
)
from erp_models.schema.responses.copy.enums import CopyState


class MaskedCopy(FrozenErpModel):
    """The masked copy of one company that an agent reads for a run (E-F25-07, BR-F25-04, BR-F25-13).

    Attributes:
        run_id (RecordId): The run the copy serves.
        company_id (CompanyId): The company the copy reproduces.
        country (str): The company's country, as a two-letter code.
        state (CopyState): Where the copy stands.
        refreshed_at (datetime): When the copy was last refreshed.
        records (Dict[str, List[Dict[str, JsonValue]]]): The masked records, by entity type.
        logs (List[str]): The masked log lines.
        events (List[Dict[str, JsonValue]]): The masked events.
        metrics (Dict[str, float]): The metrics, by name.
        COUNTRY_PATTERN (str): The shape of a country code.

    Notes:
        **A copy that is not ready holds no content**, so that a half-built or held copy is never read.
    """

    model_config = ConfigDict(extra="forbid", frozen=True)

    COUNTRY_PATTERN: ClassVar[str] = r"[A-Z]{2}"

    run_id: RecordId = Field(description="The run the copy serves.")
    company_id: CompanyId = Field(description="The company the copy reproduces.")
    country: str = Field(description="The company's country, as a two-letter code.")
    state: CopyState = Field(description="Where the copy stands.")
    refreshed_at: datetime = Field(description="When the copy was last refreshed.")
    records: Dict[str, List[Dict[str, JsonValue]]] = Field(
        default_factory=dict, description="The masked records, by entity type."
    )
    logs: List[str] = Field(default_factory=list, description="The masked log lines.")
    events: List[Dict[str, JsonValue]] = Field(default_factory=list, description="The masked events.")
    metrics: Dict[str, float] = Field(default_factory=dict, description="The metrics, by name.")

    ##############
    # Validators #
    ##############

    @field_validator("run_id", mode="before")
    def validate_run_id(cls, value: JsonValue) -> JsonValue:
        """Validate ``run_id``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The stripped text.

        Raises:
            SEMaskedCopyInvalidRunId: When it is not a non-empty text.
        """
        text = RecordId.text_of(value)
        if not isinstance(text, str) or not text.strip():
            raise SEMaskedCopyInvalidRunId(
                f"Invalid run_id: {value!r}. "  # noqa: E501
                "Must be a non-empty text."
            )
        return text.strip()

    @field_validator("company_id", mode="before")
    def validate_company_id(cls, value: JsonValue) -> JsonValue:
        """Validate ``company_id``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The stripped text.

        Raises:
            SEMaskedCopyInvalidCompanyId: When it is not a non-empty text.
        """
        text = CompanyId.text_of(value)
        if not isinstance(text, str) or not text.strip():
            raise SEMaskedCopyInvalidCompanyId(
                f"Invalid company_id: {value!r}. "  # noqa: E501
                "Must be a non-empty text."
            )
        return text.strip()

    @field_validator("country", mode="before")
    def validate_country(cls, value: JsonValue) -> JsonValue:
        """Validate ``country``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The country code, stripped and in upper case.

        Raises:
            SEMaskedCopyInvalidCountry: When it is not a two-letter country code.
        """
        if not isinstance(value, str) or re.fullmatch(cls.COUNTRY_PATTERN, value.strip().upper()) is None:
            raise SEMaskedCopyInvalidCountry(
                f"Invalid country: {value!r}. "  # noqa: E501
                "Must be a two-letter country code."
            )
        return value.strip().upper()

    @field_validator("state", mode="before")
    def validate_state(cls, value: JsonValue) -> JsonValue:
        """Validate ``state``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The member, as a ``CopyState`` or its value.

        Raises:
            SEMaskedCopyInvalidState: When it is not a ``CopyState``.
        """
        if isinstance(value, CopyState):
            return value
        if not isinstance(value, str) or value not in {member.value for member in CopyState}:
            raise SEMaskedCopyInvalidState(
                f"Invalid state: {value!r}. "  # noqa: E501
                f"Must be one of {sorted(member.value for member in CopyState)}."
            )
        return value

    @field_validator("refreshed_at", mode="before")
    def validate_refreshed_at(cls, value: JsonValue) -> datetime:
        """Validate ``refreshed_at``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            datetime: The moment, as a ``datetime`` with its time zone.

        Raises:
            SEMaskedCopyInvalidRefreshedAt: When it is not a moment in ISO 8601 with a time zone.
        """
        moment: Union[JsonValue, datetime] = value
        if isinstance(value, str):
            try:
                moment = datetime.fromisoformat(value.strip())
            except ValueError as error:
                raise SEMaskedCopyInvalidRefreshedAt(
                    f"Invalid refreshed_at: {value!r}. "  # noqa: E501
                    "Must be a moment in ISO 8601 with a time zone."
                ) from error
        if not isinstance(moment, datetime) or moment.tzinfo is None:
            raise SEMaskedCopyInvalidRefreshedAt(
                f"Invalid refreshed_at: {value!r}. "  # noqa: E501
                "Must be a moment in ISO 8601 with a time zone."
            )
        return moment

    @field_validator("records", mode="before")
    def validate_records(cls, value: JsonValue) -> JsonValue:
        """Validate ``records``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The records by entity type, or an empty dictionary when none is given.

        Raises:
            SEMaskedCopyInvalidRecords: When it is not a dictionary of lists of dictionaries under non-empty names.
        """
        if value is None:
            return {}
        if not isinstance(value, dict) or any(
            not key.strip() or not isinstance(rows, list) or any(not isinstance(row, dict) for row in rows)
            for key, rows in value.items()
        ):
            raise SEMaskedCopyInvalidRecords(
                f"Invalid records: {value!r}. "  # noqa: E501
                "Must be a dictionary of lists of dictionaries under non-empty names."
            )
        return value

    @field_validator("logs", mode="before")
    def validate_logs(cls, value: JsonValue) -> JsonValue:
        """Validate ``logs``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The log lines, or an empty list when none is given.

        Raises:
            SEMaskedCopyInvalidLogs: When it is not a list of text lines.
        """
        if value is None:
            return []
        if not isinstance(value, list) or any(not isinstance(line, str) for line in value):
            raise SEMaskedCopyInvalidLogs(
                f"Invalid logs: {value!r}. "  # noqa: E501
                "Must be a list of text lines."
            )
        return value

    @field_validator("events", mode="before")
    def validate_events(cls, value: JsonValue) -> JsonValue:
        """Validate ``events``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The events, or an empty list when none is given.

        Raises:
            SEMaskedCopyInvalidEvents: When it is not a list of dictionaries.
        """
        if value is None:
            return []
        if not isinstance(value, list) or any(not isinstance(event, dict) for event in value):
            raise SEMaskedCopyInvalidEvents(
                f"Invalid events: {value!r}. "  # noqa: E501
                "Must be a list of dictionaries."
            )
        return value

    @field_validator("metrics", mode="before")
    def validate_metrics(cls, value: JsonValue) -> JsonValue:
        """Validate ``metrics``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The metrics, or an empty dictionary when none is given.

        Raises:
            SEMaskedCopyInvalidMetrics: When it is not a dictionary of numbers under non-empty names.
        """
        if value is None:
            return {}
        if not isinstance(value, dict) or any(
            not key.strip() or isinstance(number, bool) or not isinstance(number, (int, float))
            for key, number in value.items()
        ):
            raise SEMaskedCopyInvalidMetrics(
                f"Invalid metrics: {value!r}. "  # noqa: E501
                "Must be a dictionary of numbers under non-empty names."
            )
        return value

    ####################
    # Model validators #
    ####################

    @model_validator(mode="after")
    def validate_content_only_when_ready(self) -> MaskedCopy:
        """Check that only a ready copy carries content.

        Returns:
            MaskedCopy: The model, unchanged.

        Raises:
            SEMaskedCopyContentNotReady: When a copy that is not ready has records, logs, events or metrics.
        """
        if self.state is not CopyState.READY and (self.records or self.logs or self.events or self.metrics):
            raise SEMaskedCopyContentNotReady(
                f"Invalid content for a copy in state {self.state.value!r}. "  # noqa: E501
                f"Must be empty unless the state is {CopyState.READY.value!r}."
            )
        return self

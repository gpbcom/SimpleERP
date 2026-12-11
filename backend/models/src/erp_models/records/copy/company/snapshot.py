from __future__ import annotations

# Standard library imports
import re
from typing import ClassVar, Dict, List, Optional

# Third-party imports
from pydantic import ConfigDict, Field, JsonValue, field_validator

# First-party imports
from erp_models.base.frozen_erp_model import FrozenErpModel
from erp_models.ids.company_id import CompanyId
from erp_models.records.copy.company.exceptions import (
    SECompanySnapshotInvalidCompanyId,
    SECompanySnapshotInvalidCountry,
    SECompanySnapshotInvalidEvents,
    SECompanySnapshotInvalidLogs,
    SECompanySnapshotInvalidMetrics,
    SECompanySnapshotInvalidRecords,
    SECompanySnapshotInvalidSectors,
)


class CompanySnapshot(FrozenErpModel):
    """The data of one company as read from production, before it is masked (E-F25-07, BR-F25-04, BR-F25-13).

    Attributes:
        company_id (CompanyId): The company, as a reference.
        country (str): The company's country, as a two-letter code.
        sectors (Optional[List[str]]): The company's sectors, or ``None`` when they are unknown.
        records (Dict[str, List[Dict[str, JsonValue]]]): The masked records, by entity type.
        logs (List[str]): The masked log lines.
        events (List[Dict[str, JsonValue]]): The masked events.
        metrics (Dict[str, float]): The metrics, by name.
        COUNTRY_PATTERN (str): The shape of a country code.
        SECTOR_PATTERN (str): The shape of a sector code.

    Notes:
        **It holds content before masking, so it never leaves the masking step.**
    """

    model_config = ConfigDict(extra="forbid", frozen=True)

    COUNTRY_PATTERN: ClassVar[str] = r"[A-Z]{2}"
    SECTOR_PATTERN: ClassVar[str] = r"SC\d{2}"

    company_id: CompanyId = Field(description="The company, as a reference.")
    country: str = Field(description="The company's country, as a two-letter code.")
    sectors: Optional[List[str]] = Field(
        default=None, description="The company's sectors, or None when they are unknown."
    )
    records: Dict[str, List[Dict[str, JsonValue]]] = Field(
        default_factory=dict, description="The masked records, by entity type."
    )
    logs: List[str] = Field(default_factory=list, description="The masked log lines.")
    events: List[Dict[str, JsonValue]] = Field(default_factory=list, description="The masked events.")
    metrics: Dict[str, float] = Field(default_factory=dict, description="The metrics, by name.")

    ##############
    # Validators #
    ##############

    @field_validator("company_id", mode="before")
    def validate_company_id(cls, value: JsonValue) -> JsonValue:
        """Validate ``company_id``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The stripped text.

        Raises:
            SECompanySnapshotInvalidCompanyId: When it is not a non-empty text.
        """
        text = CompanyId.text_of(value)
        if not isinstance(text, str) or not text.strip():
            raise SECompanySnapshotInvalidCompanyId(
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
            SECompanySnapshotInvalidCountry: When it is not a two-letter country code.
        """
        if not isinstance(value, str) or re.fullmatch(cls.COUNTRY_PATTERN, value.strip().upper()) is None:
            raise SECompanySnapshotInvalidCountry(
                f"Invalid country: {value!r}. "  # noqa: E501
                "Must be a two-letter country code."
            )
        return value.strip().upper()

    @field_validator("sectors", mode="before")
    def validate_sectors(cls, value: JsonValue) -> JsonValue:
        """Validate ``sectors``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The sector codes, or ``None`` when they are unknown.

        Raises:
            SECompanySnapshotInvalidSectors: When it is not a list of sector codes such as ``SC01``.
        """
        if value is None:
            return None
        if not isinstance(value, list) or any(
            not isinstance(item, str) or re.fullmatch(cls.SECTOR_PATTERN, item) is None for item in value
        ):
            raise SECompanySnapshotInvalidSectors(
                f"Invalid sectors: {value!r}. "  # noqa: E501
                "Must be a list of sector codes such as 'SC01'."
            )
        return value

    @field_validator("records", mode="before")
    def validate_records(cls, value: JsonValue) -> JsonValue:
        """Validate ``records``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The records by entity type, or an empty dictionary when none is given.

        Raises:
            SECompanySnapshotInvalidRecords: When it is not a dictionary of lists of dictionaries under non-empty names.
        """
        if value is None:
            return {}
        if not isinstance(value, dict) or any(
            not key.strip() or not isinstance(rows, list) or any(not isinstance(row, dict) for row in rows)
            for key, rows in value.items()
        ):
            raise SECompanySnapshotInvalidRecords(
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
            SECompanySnapshotInvalidLogs: When it is not a list of text lines.
        """
        if value is None:
            return []
        if not isinstance(value, list) or any(not isinstance(line, str) for line in value):
            raise SECompanySnapshotInvalidLogs(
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
            SECompanySnapshotInvalidEvents: When it is not a list of dictionaries.
        """
        if value is None:
            return []
        if not isinstance(value, list) or any(not isinstance(event, dict) for event in value):
            raise SECompanySnapshotInvalidEvents(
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
            SECompanySnapshotInvalidMetrics: When it is not a dictionary of numbers under non-empty names.
        """
        if value is None:
            return {}
        if not isinstance(value, dict) or any(
            not key.strip() or isinstance(number, bool) or not isinstance(number, (int, float))
            for key, number in value.items()
        ):
            raise SECompanySnapshotInvalidMetrics(
                f"Invalid metrics: {value!r}. "  # noqa: E501
                "Must be a dictionary of numbers under non-empty names."
            )
        return value

from __future__ import annotations

# Standard library imports
from datetime import datetime
from typing import Union

# Third-party imports
from pydantic import BaseModel, ConfigDict, Field, JsonValue, field_validator

# First-party imports
from erp_models.ids.company_id import CompanyId
from erp_models.ids.record_id import RecordId
from erp_models.schema.responses.copy.enums import CopyState
from erp_models.schema.responses.copy.exceptions import (
    SECopySummaryInvalidCompanyId,
    SECopySummaryInvalidRefreshedAt,
    SECopySummaryInvalidRunId,
    SECopySummaryInvalidState,
)


class CopySummary(BaseModel):
    """What the API says of one masked copy: its run, company, state and last refresh, never its content (E-F25-07).

    Attributes:
        run_id (RecordId): The run the copy is built for.
        company_id (CompanyId): The company the copy is of.
        state (CopyState): Where the copy stands.
        refreshed_at (datetime): When the copy was last refreshed.
    """

    model_config = ConfigDict(extra="forbid", frozen=True)

    run_id: RecordId = Field(description="The run the copy is built for.")
    company_id: CompanyId = Field(description="The company the copy is of.")
    state: CopyState = Field(description="Where the copy stands.")
    refreshed_at: datetime = Field(description="When the copy was last refreshed.")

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
            SECopySummaryInvalidRunId: When it is not a non-empty text.
        """
        text = RecordId.text_of(value)
        if not isinstance(text, str) or not text.strip():
            raise SECopySummaryInvalidRunId(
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
            SECopySummaryInvalidCompanyId: When it is not a non-empty text.
        """
        text = CompanyId.text_of(value)
        if not isinstance(text, str) or not text.strip():
            raise SECopySummaryInvalidCompanyId(
                f"Invalid company_id: {value!r}. "  # noqa: E501
                "Must be a non-empty text."
            )
        return text.strip()

    @field_validator("state", mode="before")
    def validate_state(cls, value: JsonValue) -> JsonValue:
        """Validate ``state``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The member, as a ``CopyState`` or its value.

        Raises:
            SECopySummaryInvalidState: When it is not a ``CopyState``.
        """
        if isinstance(value, CopyState):
            return value
        if not isinstance(value, str) or value not in {member.value for member in CopyState}:
            raise SECopySummaryInvalidState(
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
            SECopySummaryInvalidRefreshedAt: When it is not a moment in ISO 8601 with a time zone.
        """
        moment: Union[JsonValue, datetime] = value
        if isinstance(value, str):
            try:
                moment = datetime.fromisoformat(value.strip())
            except ValueError as error:
                raise SECopySummaryInvalidRefreshedAt(
                    f"Invalid refreshed_at: {value!r}. "  # noqa: E501
                    "Must be a moment in ISO 8601 with a time zone."
                ) from error
        if not isinstance(moment, datetime) or moment.tzinfo is None:
            raise SECopySummaryInvalidRefreshedAt(
                f"Invalid refreshed_at: {value!r}. "  # noqa: E501
                "Must be a moment in ISO 8601 with a time zone."
            )
        return moment

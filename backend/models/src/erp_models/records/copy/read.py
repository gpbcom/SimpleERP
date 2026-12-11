from __future__ import annotations

# Standard library imports
from datetime import datetime
from typing import Optional, Union

# Third-party imports
from pydantic import ConfigDict, Field, JsonValue, field_validator, model_validator

# First-party imports
from erp_models.base.frozen_erp_model import FrozenErpModel
from erp_models.ids.company_id import CompanyId
from erp_models.ids.record_id import RecordId
from erp_models.records.copy.enums import ReadOutcome
from erp_models.records.copy.exceptions import (
    SECopyReadInvalidCompanyId,
    SECopyReadInvalidOutcome,
    SECopyReadInvalidReadAt,
    SECopyReadInvalidReason,
    SECopyReadInvalidRunId,
    SECopyReadInvalidTool,
    SECopyReadRefusalWithoutReason,
)


class CopyRead(FrozenErpModel):
    """One read of a masked copy by an agent, served or refused, kept as a reference (E-F25-07, BR-F25-04).

    Attributes:
        run_id (RecordId): The run that made the read.
        company_id (CompanyId): The company whose copy was read.
        tool (str): The tool the agent called.
        outcome (ReadOutcome): Whether the read was served or refused.
        read_at (datetime): When the read happened.
        reason (Optional[str]): Why a read was refused.

    Notes:
        ``tool`` is free text, because a refused call may name a tool that is not one of ``CopyTool``.
        No field holds the content that was read.
    """

    model_config = ConfigDict(extra="forbid", frozen=True)

    run_id: RecordId = Field(description="The run that made the read.")
    company_id: CompanyId = Field(description="The company whose copy was read.")
    tool: str = Field(description="The tool the agent called.")
    outcome: ReadOutcome = Field(description="Whether the read was served or refused.")
    read_at: datetime = Field(description="When the read happened.")
    reason: Optional[str] = Field(default=None, description="Why a read was refused.")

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
            SECopyReadInvalidRunId: When it is not a non-empty text.
        """
        text = RecordId.text_of(value)
        if not isinstance(text, str) or not text.strip():
            raise SECopyReadInvalidRunId(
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
            SECopyReadInvalidCompanyId: When it is not a non-empty text.
        """
        text = CompanyId.text_of(value)
        if not isinstance(text, str) or not text.strip():
            raise SECopyReadInvalidCompanyId(
                f"Invalid company_id: {value!r}. "  # noqa: E501
                "Must be a non-empty text."
            )
        return text.strip()

    @field_validator("tool", mode="before")
    def validate_tool(cls, value: JsonValue) -> JsonValue:
        """Validate ``tool``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The stripped text.

        Raises:
            SECopyReadInvalidTool: When it is not a non-empty text.
        """
        if not isinstance(value, str) or not value.strip():
            raise SECopyReadInvalidTool(
                f"Invalid tool: {value!r}. "  # noqa: E501
                "Must be a non-empty text."
            )
        return value.strip()

    @field_validator("outcome", mode="before")
    def validate_outcome(cls, value: JsonValue) -> JsonValue:
        """Validate ``outcome``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The member, as a ``ReadOutcome`` or its value.

        Raises:
            SECopyReadInvalidOutcome: When it is not a ``ReadOutcome``.
        """
        if isinstance(value, ReadOutcome):
            return value
        if not isinstance(value, str) or value not in {member.value for member in ReadOutcome}:
            raise SECopyReadInvalidOutcome(
                f"Invalid outcome: {value!r}. "  # noqa: E501
                f"Must be one of {sorted(member.value for member in ReadOutcome)}."
            )
        return value

    @field_validator("read_at", mode="before")
    def validate_read_at(cls, value: JsonValue) -> datetime:
        """Validate ``read_at``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            datetime: The moment, as a ``datetime`` with its time zone.

        Raises:
            SECopyReadInvalidReadAt: When it is not a moment in ISO 8601 with a time zone.
        """
        moment: Union[JsonValue, datetime] = value
        if isinstance(value, str):
            try:
                moment = datetime.fromisoformat(value.strip())
            except ValueError as error:
                raise SECopyReadInvalidReadAt(
                    f"Invalid read_at: {value!r}. "  # noqa: E501
                    "Must be a moment in ISO 8601 with a time zone."
                ) from error
        if not isinstance(moment, datetime) or moment.tzinfo is None:
            raise SECopyReadInvalidReadAt(
                f"Invalid read_at: {value!r}. "  # noqa: E501
                "Must be a moment in ISO 8601 with a time zone."
            )
        return moment

    @field_validator("reason", mode="before")
    def validate_reason(cls, value: JsonValue) -> JsonValue:
        """Validate ``reason``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The stripped text, or ``None`` when none is given.

        Raises:
            SECopyReadInvalidReason: When it is not a non-empty text.
        """
        if value is None:
            return None
        if not isinstance(value, str) or not value.strip():
            raise SECopyReadInvalidReason(
                f"Invalid reason: {value!r}. "  # noqa: E501
                "Must be a non-empty text."
            )
        return value.strip()

    ####################
    # Model validators #
    ####################

    @model_validator(mode="after")
    def validate_refusal_has_a_reason(self) -> CopyRead:
        """Check that a refused read says why.

        Returns:
            CopyRead: The model, unchanged.

        Raises:
            SECopyReadRefusalWithoutReason: When a refused read has no reason.
        """
        if self.outcome is ReadOutcome.REFUSED and self.reason is None:
            raise SECopyReadRefusalWithoutReason(
                f"Invalid reason: {self.reason!r}. "  # noqa: E501
                f"Must be given for a {ReadOutcome.REFUSED.value!r} read."
            )
        return self

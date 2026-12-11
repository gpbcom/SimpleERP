from __future__ import annotations

# Standard library imports
from datetime import datetime
from typing import ClassVar, Optional, Union

# Third-party imports
from pydantic import ConfigDict, Field, JsonValue, field_validator, model_validator

# First-party imports
from erp_models.base.frozen_erp_model import FrozenErpModel
from erp_models.ids.record_id import RecordId
from erp_models.records.platform.audit.entry import AuditEntry
from erp_models.records.platform.audit.enums import AuditKind
from erp_models.schema.requests.platform.audit.exceptions import (
    SEAuditQueryInvalidKind,
    SEAuditQueryInvalidLimit,
    SEAuditQueryInvalidOffset,
    SEAuditQueryInvalidRequest,
    SEAuditQueryInvalidRunId,
    SEAuditQueryInvalidSince,
    SEAuditQueryInvalidUntil,
)


class AuditQuery(FrozenErpModel):
    """What the audit trail is asked for: its filters and its page (UC-F25-17).

    Attributes:
        REQUEST_MIN (int): The smallest request number.
        OFFSET_MIN (int): The smallest offset.
        LIMIT_MIN (int): The smallest page size.
        LIMIT_MAX (int): The largest page size.
        kind (Optional[AuditKind]): Keep only the entries of this kind.
        request (Optional[int]): Keep only the entries of this request.
        run_id (Optional[RecordId]): Keep only the entries of this agent run.
        since (Optional[datetime]): Keep only the entries from this date on, timezone-aware.
        until (Optional[datetime]): Keep only the entries up to this date, timezone-aware.
        offset (int): How many entries to skip.
        limit (int): How many entries a page holds.

    Notes:
        - A date is accepted as a timezone-aware ``datetime`` or as ISO 8601 text with its offset.
        - **An ``until`` before the ``since`` is refused**, as no entry could match.
    """

    REQUEST_MIN: ClassVar[int] = 1
    OFFSET_MIN: ClassVar[int] = 0
    LIMIT_MIN: ClassVar[int] = 1
    LIMIT_MAX: ClassVar[int] = 200

    model_config = ConfigDict(extra="forbid", frozen=True)

    kind: Optional[AuditKind] = Field(default=None, description="Keep only the entries of this kind.")
    request: Optional[int] = Field(default=None, description="Keep only the entries of this request.")
    run_id: Optional[RecordId] = Field(default=None, description="Keep only the entries of this agent run.")
    since: Optional[datetime] = Field(default=None, description="Keep only the entries from this date on.")
    until: Optional[datetime] = Field(default=None, description="Keep only the entries up to this date.")
    offset: int = Field(default=0, description="How many entries to skip.")
    limit: int = Field(default=50, description="How many entries a page holds.")

    ##############
    # Validators #
    ##############

    @field_validator("kind", mode="before")
    def validate_kind(cls, value: JsonValue) -> JsonValue:
        """Validate ``kind``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The kind, as an ``AuditKind`` or its value, or the default for ``None``.

        Raises:
            SEAuditQueryInvalidKind: When it is not one of the kinds.
        """
        if value is None:
            return cls.model_fields["kind"].get_default(call_default_factory=True)
        if isinstance(value, AuditKind):
            return value
        if not isinstance(value, str) or value not in {member.value for member in AuditKind}:
            raise SEAuditQueryInvalidKind(
                f"Invalid kind: {value!r}. "  # noqa: E501
                f"Must be one of {[member.value for member in AuditKind]}."
            )
        return value

    @field_validator("request", mode="before")
    def validate_request(cls, value: JsonValue) -> JsonValue:
        """Validate ``request``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The number, or the default for ``None``.

        Raises:
            SEAuditQueryInvalidRequest: When it is not an integer of ``REQUEST_MIN`` or more.
        """
        if value is None:
            return cls.model_fields["request"].get_default(call_default_factory=True)
        if isinstance(value, bool) or not isinstance(value, int) or value < cls.REQUEST_MIN:
            raise SEAuditQueryInvalidRequest(
                f"Invalid request: {value!r}. "  # noqa: E501
                f"Must be an integer of {cls.REQUEST_MIN} or more."
            )
        return value

    @field_validator("run_id", mode="before")
    def validate_run_id(cls, value: JsonValue) -> JsonValue:
        """Validate ``run_id``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The stripped run identifier, or the default for ``None``.

        Raises:
            SEAuditQueryInvalidRunId: When it is not a non-empty text.
        """
        text = RecordId.text_of(value)
        if value is None:
            return cls.model_fields["run_id"].get_default(call_default_factory=True)
        if not isinstance(text, str) or not text.strip():
            raise SEAuditQueryInvalidRunId(
                f"Invalid run_id: {value!r}. "  # noqa: E501
                "Must be a non-empty text."
            )
        return text.strip()

    @field_validator("since", mode="before")
    def validate_since(cls, value: JsonValue) -> Union[JsonValue, datetime]:
        """Validate ``since``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            Union[JsonValue, datetime]: The timezone-aware date, or ``None``.

        Raises:
            SEAuditQueryInvalidSince: When it is not a timezone-aware date.
        """
        if value is None:
            return None
        parsed = AuditEntry.aware_date(value)
        if parsed is None:
            raise SEAuditQueryInvalidSince(
                f"Invalid since: {value!r}. "  # noqa: E501
                "Must be a timezone-aware ISO 8601 date."
            )
        return parsed

    @field_validator("until", mode="before")
    def validate_until(cls, value: JsonValue) -> Union[JsonValue, datetime]:
        """Validate ``until``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            Union[JsonValue, datetime]: The timezone-aware date, or ``None``.

        Raises:
            SEAuditQueryInvalidUntil: When it is not a timezone-aware date.
        """
        if value is None:
            return None
        parsed = AuditEntry.aware_date(value)
        if parsed is None:
            raise SEAuditQueryInvalidUntil(
                f"Invalid until: {value!r}. "  # noqa: E501
                "Must be a timezone-aware ISO 8601 date."
            )
        return parsed

    @field_validator("offset", mode="before")
    def validate_offset(cls, value: JsonValue) -> JsonValue:
        """Validate ``offset``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The offset, or its default for ``None``.

        Raises:
            SEAuditQueryInvalidOffset: When it is not an integer of ``OFFSET_MIN`` or more.
        """
        if value is None:
            return cls.model_fields["offset"].get_default(call_default_factory=True)
        if isinstance(value, bool) or not isinstance(value, int) or value < cls.OFFSET_MIN:
            raise SEAuditQueryInvalidOffset(
                f"Invalid offset: {value!r}. "  # noqa: E501
                f"Must be an integer of {cls.OFFSET_MIN} or more."
            )
        return value

    @field_validator("limit", mode="before")
    def validate_limit(cls, value: JsonValue) -> JsonValue:
        """Validate ``limit``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The limit, or its default for ``None``.

        Raises:
            SEAuditQueryInvalidLimit: When it is not an integer within its bounds.
        """
        if value is None:
            return cls.model_fields["limit"].get_default(call_default_factory=True)
        if isinstance(value, bool) or not isinstance(value, int) or not cls.LIMIT_MIN <= value <= cls.LIMIT_MAX:
            raise SEAuditQueryInvalidLimit(
                f"Invalid limit: {value!r}. "  # noqa: E501
                f"Must be in [{cls.LIMIT_MIN}, {cls.LIMIT_MAX}]."
            )
        return value

    @model_validator(mode="after")
    def validate_period(self) -> AuditQuery:
        """Validate the two dates together.

        Returns:
            AuditQuery: The query itself.

        Raises:
            SEAuditQueryInvalidUntil: When ``until`` is before ``since``.
        """
        if self.since is not None and self.until is not None and self.until < self.since:
            raise SEAuditQueryInvalidUntil(
                f"Invalid until: {self.until.isoformat()!r}. "  # noqa: E501
                f"Must not be before since: {self.since.isoformat()!r}."
            )
        return self

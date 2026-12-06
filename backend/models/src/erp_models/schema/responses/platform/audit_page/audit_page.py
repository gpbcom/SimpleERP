from __future__ import annotations

# Standard library imports
from typing import ClassVar, List

# Third-party imports
from pydantic import BaseModel, ConfigDict, Field, JsonValue, field_validator

# First-party imports
from erp_models.records.platform.audit_entry.audit_entry import AuditEntry
from erp_models.schema.responses.platform.audit_page.exceptions import (
    SEAuditPageInvalidEntries,
    SEAuditPageInvalidLimit,
    SEAuditPageInvalidOffset,
    SEAuditPageInvalidTotal,
)


class AuditPage(BaseModel):
    """One page of the audit trail (UC-F25-17: every list is paged).

    Attributes:
        TOTAL_MIN (int): The smallest total.
        OFFSET_MIN (int): The smallest offset.
        LIMIT_MIN (int): The smallest page size.
        entries (List[AuditEntry]): The entries of the page.
        total (int): How many entries match the query, all pages together.
        offset (int): How many entries were skipped.
        limit (int): How many entries a page holds at most.
    """

    TOTAL_MIN: ClassVar[int] = 0
    OFFSET_MIN: ClassVar[int] = 0
    LIMIT_MIN: ClassVar[int] = 1

    model_config = ConfigDict(extra="forbid", frozen=True)

    entries: List[AuditEntry] = Field(default_factory=list, description="The entries of the page.")
    total: int = Field(default=0, description="How many entries match the query, all pages together.")
    offset: int = Field(default=0, description="How many entries were skipped.")
    limit: int = Field(default=50, description="How many entries a page holds at most.")

    ##############
    # Validators #
    ##############

    @field_validator("entries", mode="before")
    def validate_entries(cls, value: JsonValue) -> JsonValue:
        """Validate ``entries``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The entries, or the default for ``None``.

        Raises:
            SEAuditPageInvalidEntries: When it is not a list of entries or of mappings of one.
        """
        if value is None:
            return cls.model_fields["entries"].get_default(call_default_factory=True)
        if not isinstance(value, list) or not all(isinstance(item, (AuditEntry, dict)) for item in value):
            raise SEAuditPageInvalidEntries(
                f"Invalid entries: {value!r}. "  # noqa: E501
                "Must be a list of audit entries."
            )
        return value

    @field_validator("total", mode="before")
    def validate_total(cls, value: JsonValue) -> JsonValue:
        """Validate ``total``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The total, or its default for ``None``.

        Raises:
            SEAuditPageInvalidTotal: When it is not an integer of ``TOTAL_MIN`` or more.
        """
        if value is None:
            return cls.model_fields["total"].get_default(call_default_factory=True)
        if isinstance(value, bool) or not isinstance(value, int) or value < cls.TOTAL_MIN:
            raise SEAuditPageInvalidTotal(
                f"Invalid total: {value!r}. "  # noqa: E501
                f"Must be an integer of {cls.TOTAL_MIN} or more."
            )
        return value

    @field_validator("offset", mode="before")
    def validate_offset(cls, value: JsonValue) -> JsonValue:
        """Validate ``offset``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The offset, or its default for ``None``.

        Raises:
            SEAuditPageInvalidOffset: When it is not an integer of ``OFFSET_MIN`` or more.
        """
        if value is None:
            return cls.model_fields["offset"].get_default(call_default_factory=True)
        if isinstance(value, bool) or not isinstance(value, int) or value < cls.OFFSET_MIN:
            raise SEAuditPageInvalidOffset(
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
            SEAuditPageInvalidLimit: When it is not an integer of ``LIMIT_MIN`` or more.
        """
        if value is None:
            return cls.model_fields["limit"].get_default(call_default_factory=True)
        if isinstance(value, bool) or not isinstance(value, int) or value < cls.LIMIT_MIN:
            raise SEAuditPageInvalidLimit(
                f"Invalid limit: {value!r}. "  # noqa: E501
                f"Must be an integer of {cls.LIMIT_MIN} or more."
            )
        return value

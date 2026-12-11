from __future__ import annotations

# Standard library imports
import re
from typing import ClassVar, Optional

# Third-party imports
from pydantic import ConfigDict, Field, JsonValue, field_validator, model_validator

# First-party imports
from erp_models.base.frozen_erp_model import FrozenErpModel
from erp_models.ids.record_id import RecordId
from erp_models.records.agent.devops_agent.run.enums import ReadTarget
from erp_models.records.agent.devops_agent.run.exceptions import (
    SEDevOpsAgentReadInvalidCustomerRef,
    SEDevOpsAgentReadInvalidReference,
    SEDevOpsAgentReadInvalidTarget,
)


class DevOpsAgentRead(FrozenErpModel):
    """One read an agent made during a run, kept as a reference (E-F25-10, BR-F25-11, BR-F25-04).

    Attributes:
        target (ReadTarget): What was read.
        reference (str): The reference of what was read, such as a repository at a branch.
        customer_ref (Optional[RecordId]): The customer whose masked copy was read, only for a masked copy.
        REFERENCE_MAX (int): The longest reference.
        REFERENCE_PATTERN (str): The shape of a reference, one word with no space.
        CUSTOMER_REF_MAX (int): The longest customer reference.
        CUSTOMER_REF_PATTERN (str): The shape of a customer reference.

    Notes:
        References only are kept, never content.
        No field holds a customer's text, a file's text or a message, so that the record holds no customer data.
    """

    model_config = ConfigDict(extra="forbid", frozen=True)

    REFERENCE_MAX: ClassVar[int] = 512
    REFERENCE_PATTERN: ClassVar[str] = r"\S+"
    CUSTOMER_REF_MAX: ClassVar[int] = 128
    CUSTOMER_REF_PATTERN: ClassVar[str] = r"\S+"

    target: ReadTarget = Field(description="What was read.")
    reference: str = Field(description="The reference of what was read, never its content.")
    customer_ref: Optional[RecordId] = Field(
        default=None, description="The customer whose masked copy was read, only for a masked copy."
    )

    ##############
    # Validators #
    ##############

    @field_validator("target", mode="before")
    def validate_target(cls, value: JsonValue) -> JsonValue:
        """Validate ``target``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The member, as a ``ReadTarget`` or its value.

        Raises:
            SEDevOpsAgentReadInvalidTarget: When it is not a ``ReadTarget``.
        """
        if isinstance(value, ReadTarget):
            return value
        if not isinstance(value, str) or value not in {member.value for member in ReadTarget}:
            raise SEDevOpsAgentReadInvalidTarget(
                f"Invalid target: {value!r}. "  # noqa: E501
                f"Must be one of {sorted(member.value for member in ReadTarget)}."
            )
        return value

    @field_validator("reference", mode="before")
    def validate_reference(cls, value: JsonValue) -> JsonValue:
        """Validate ``reference``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The stripped text.

        Raises:
            SEDevOpsAgentReadInvalidReference: When it is not a reference without space.
        """
        if (
            not isinstance(value, str)
            or len(value.strip()) > cls.REFERENCE_MAX
            or re.fullmatch(cls.REFERENCE_PATTERN, value.strip()) is None
        ):
            raise SEDevOpsAgentReadInvalidReference(
                f"Invalid reference: {value!r}. "  # noqa: E501
                f"Must be a reference without space of at most {cls.REFERENCE_MAX} characters."
            )
        return value.strip()

    @field_validator("customer_ref", mode="before")
    def validate_customer_ref(cls, value: JsonValue) -> JsonValue:
        """Validate ``customer_ref``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The stripped reference, or ``None`` when none is given.

        Raises:
            SEDevOpsAgentReadInvalidCustomerRef: When it is not a reference without space.
        """
        text = RecordId.text_of(value)
        if value is None:
            return None
        if (
            not isinstance(text, str)
            or len(text.strip()) > cls.CUSTOMER_REF_MAX
            or re.fullmatch(cls.CUSTOMER_REF_PATTERN, text.strip()) is None
        ):
            raise SEDevOpsAgentReadInvalidCustomerRef(
                f"Invalid customer_ref: {value!r}. "  # noqa: E501
                f"Must be a reference without space of at most {cls.CUSTOMER_REF_MAX} characters."
            )
        return text.strip()

    ####################
    # Model validators #
    ####################

    @model_validator(mode="after")
    def validate_customer_ref_matches_target(self) -> DevOpsAgentRead:
        """Check that a customer goes with a masked copy, and only with it.

        Returns:
            DevOpsAgentRead: The model, unchanged.

        Raises:
            SEDevOpsAgentReadInvalidCustomerRef: When a masked copy has no customer, or another target has one.
        """
        if (self.target is ReadTarget.MASKED_COPY) != (self.customer_ref is not None):
            raise SEDevOpsAgentReadInvalidCustomerRef(
                f"Invalid customer_ref: {self.customer_ref!r}. "  # noqa: E501
                f"Must be given for a {ReadTarget.MASKED_COPY.value!r} target, and only for it."
            )
        return self

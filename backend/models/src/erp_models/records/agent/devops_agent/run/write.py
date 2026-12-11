from __future__ import annotations

# Standard library imports
import re
from typing import ClassVar

# Third-party imports
from pydantic import ConfigDict, Field, JsonValue, field_validator

# First-party imports
from erp_models.base.frozen_erp_model import FrozenErpModel
from erp_models.records.agent.devops_agent.run.enums import WriteKind
from erp_models.records.agent.devops_agent.run.exceptions import (
    SEDevOpsAgentWriteInvalidKind,
    SEDevOpsAgentWriteInvalidReference,
)


class DevOpsAgentWrite(FrozenErpModel):
    """One write an agent made during a run, kept as a reference (E-F25-10, BR-F25-11, BR-F25-05).

    Attributes:
        kind (WriteKind): What was written.
        reference (str): The reference of what was written, such as a pull request.
        REFERENCE_MAX (int): The longest reference.
        REFERENCE_PATTERN (str): The shape of a reference, one word with no space.

    Notes:
        References only are kept, never content.
        No field holds a customer's text, a file's text or a message, so that the record holds no customer data.
        There is no merge kind, because an agent never merges or deploys (BR-F25-05).
    """

    model_config = ConfigDict(extra="forbid", frozen=True)

    REFERENCE_MAX: ClassVar[int] = 512
    REFERENCE_PATTERN: ClassVar[str] = r"\S+"

    kind: WriteKind = Field(description="What was written.")
    reference: str = Field(description="The reference of what was written, never its content.")

    ##############
    # Validators #
    ##############

    @field_validator("kind", mode="before")
    def validate_kind(cls, value: JsonValue) -> JsonValue:
        """Validate ``kind``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The member, as a ``WriteKind`` or its value.

        Raises:
            SEDevOpsAgentWriteInvalidKind: When it is not a ``WriteKind``.
        """
        if isinstance(value, WriteKind):
            return value
        if not isinstance(value, str) or value not in {member.value for member in WriteKind}:
            raise SEDevOpsAgentWriteInvalidKind(
                f"Invalid kind: {value!r}. "  # noqa: E501
                f"Must be one of {sorted(member.value for member in WriteKind)}."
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
            SEDevOpsAgentWriteInvalidReference: When it is not a reference without space.
        """
        if (
            not isinstance(value, str)
            or len(value.strip()) > cls.REFERENCE_MAX
            or re.fullmatch(cls.REFERENCE_PATTERN, value.strip()) is None
        ):
            raise SEDevOpsAgentWriteInvalidReference(
                f"Invalid reference: {value!r}. "  # noqa: E501
                f"Must be a reference without space of at most {cls.REFERENCE_MAX} characters."
            )
        return value.strip()

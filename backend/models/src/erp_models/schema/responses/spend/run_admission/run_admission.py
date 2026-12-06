from __future__ import annotations

# Standard library imports
import re
from typing import ClassVar, Optional, Union

# Third-party imports
from pydantic import BaseModel, ConfigDict, Field, JsonValue, field_validator

# First-party imports
from erp_models.schema.responses.spend.budget_status.budget_status import BudgetStatus
from erp_models.schema.responses.spend.run_admission.enums import AdmissionDecision
from erp_models.schema.responses.spend.run_admission.exceptions import (
    SERunAdmissionInvalidDecision,
    SERunAdmissionInvalidRequest,
    SERunAdmissionInvalidStatus,
    SERunAdmissionInvalidTurnLimit,
    SERunAdmissionInvalidWorkKind,
)


class RunAdmission(BaseModel):
    """The decision to admit or stop an agent run against its request's budget (D398, BR-F25-11).

    Attributes:
        request (int): The number of the request.
        work_kind (str): The kind of work the run would do.
        decision (AdmissionDecision): Whether the run is allowed or stopped.
        turn_limit (Optional[int]): The turns the run may take, or ``None`` for no cap.
        status (BudgetStatus): Where the request stands against its budget.
        REQUEST_MIN (int): The lowest request number.
        WORK_KIND_MAX (int): The longest work kind.
        WORK_KIND_PATTERN (str): The shape of a work kind.
        TURN_LIMIT_MIN (int): The fewest turns.
    """

    model_config = ConfigDict(extra="forbid", frozen=True)

    REQUEST_MIN: ClassVar[int] = 1
    WORK_KIND_MAX: ClassVar[int] = 128
    WORK_KIND_PATTERN: ClassVar[str] = r"\S+"
    TURN_LIMIT_MIN: ClassVar[int] = 1

    request: int = Field(description="The number of the request.")
    work_kind: str = Field(description="The kind of work the run would do.")
    decision: AdmissionDecision = Field(description="Whether the run is allowed or stopped.")
    turn_limit: Optional[int] = Field(default=None, description="The turns the run may take, or none for no cap.")
    status: BudgetStatus = Field(description="Where the request stands against its budget.")

    ##############
    # Validators #
    ##############

    @field_validator("request", mode="before")
    def validate_request(cls, value: JsonValue) -> JsonValue:
        """Validate ``request``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The number, unchanged.

        Raises:
            SERunAdmissionInvalidRequest: When it is not a whole number of at least ``REQUEST_MIN``.
        """
        if isinstance(value, bool) or not isinstance(value, int) or value < cls.REQUEST_MIN:
            raise SERunAdmissionInvalidRequest(
                f"Invalid request: {value!r}. "  # noqa: E501
                f"Must be a whole number of at least {cls.REQUEST_MIN}."
            )
        return value

    @field_validator("work_kind", mode="before")
    def validate_work_kind(cls, value: JsonValue) -> JsonValue:
        """Validate ``work_kind``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The stripped text.

        Raises:
            SERunAdmissionInvalidWorkKind: When it is not a text without space of at most ``WORK_KIND_MAX`` characters.
        """
        if (
            not isinstance(value, str)
            or len(value.strip()) > cls.WORK_KIND_MAX
            or re.fullmatch(cls.WORK_KIND_PATTERN, value.strip()) is None
        ):
            raise SERunAdmissionInvalidWorkKind(
                f"Invalid work_kind: {value!r}. "  # noqa: E501
                f"Must be a text without space of at most {cls.WORK_KIND_MAX} characters."
            )
        return value.strip()

    @field_validator("decision", mode="before")
    def validate_decision(cls, value: JsonValue) -> Union[AdmissionDecision, str]:
        """Validate ``decision``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            Union[AdmissionDecision, str]: The member or its value.

        Raises:
            SERunAdmissionInvalidDecision: When it is not a ``AdmissionDecision``.
        """
        if isinstance(value, AdmissionDecision):
            return value
        if not isinstance(value, str) or value.strip() not in {member.value for member in AdmissionDecision}:
            raise SERunAdmissionInvalidDecision(
                f"Invalid decision: {value!r}. "  # noqa: E501
                f"Must be one of {[member.value for member in AdmissionDecision]}."
            )
        return value.strip()

    @field_validator("turn_limit", mode="before")
    def validate_turn_limit(cls, value: JsonValue) -> JsonValue:
        """Validate ``turn_limit``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The number unchanged, or ``None`` when none is given.

        Raises:
            SERunAdmissionInvalidTurnLimit: When it is not a whole number of at least ``TURN_LIMIT_MIN``.
        """
        if value is None:
            return None
        if isinstance(value, bool) or not isinstance(value, int) or value < cls.TURN_LIMIT_MIN:
            raise SERunAdmissionInvalidTurnLimit(
                f"Invalid turn_limit: {value!r}. "  # noqa: E501
                f"Must be a whole number of at least {cls.TURN_LIMIT_MIN}."
            )
        return value

    @field_validator("status", mode="before")
    def validate_status(cls, value: JsonValue) -> Union[BudgetStatus, JsonValue]:
        """Validate ``status``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            Union[BudgetStatus, JsonValue]: The status, or the fields to build it, left to ``BudgetStatus`` to validate.

        Raises:
            SERunAdmissionInvalidStatus: When it is neither a ``BudgetStatus`` nor its fields.
        """
        if not isinstance(value, (BudgetStatus, dict)):
            raise SERunAdmissionInvalidStatus(
                f"Invalid status: {value!r}. "  # noqa: E501
                "Must be a BudgetStatus or its fields."
            )
        return value

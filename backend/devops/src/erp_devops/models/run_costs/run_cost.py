from __future__ import annotations

# Standard library imports
import re
from decimal import Decimal, InvalidOperation
from typing import ClassVar

# Third-party imports
from pydantic import BaseModel, ConfigDict, Field, JsonValue, field_validator

# First-party imports
from erp_devops.models.run_costs.exceptions.run_cost_exceptions import (
    SERunCostInvalidCostEur,
    SERunCostInvalidRequest,
    SERunCostInvalidRunId,
    SERunCostInvalidTurns,
    SERunCostInvalidWorkKind,
)


class RunCost(BaseModel):
    """What one agent run cost, as one line of a request's costs (UC-F25-18, BR-F25-11, E-F25-10).

    Attributes:
        RUN_ID_MAX (int): The longest run identifier.
        RUN_ID_PATTERN (str): The shape of a run identifier, the one of ``DevopsAgentRun``.
        REQUEST_MIN (int): The lowest request number.
        WORK_KIND_MAX (int): The longest kind of work.
        WORK_KIND_PATTERN (str): The shape of a kind of work, the one of the workflow of ``DevopsAgentRun``.
        COST_EUR_MIN (Decimal): The lowest cost.
        COST_EUR_PLACES (int): The decimals of a cost.
        TURNS_MIN (int): The fewest turns.
        run_id (str): The identifier of the run.
        request (int): The number of the request the run served.
        work_kind (str): The kind of work the run did.
        cost_eur (Decimal): What the run cost, in euros.
        turns (int): How many turns the agent took.

    Notes:
        References and figures only are kept, never content.
    """

    model_config = ConfigDict(extra="forbid", frozen=True)

    RUN_ID_MAX: ClassVar[int] = 128
    RUN_ID_PATTERN: ClassVar[str] = r"[A-Za-z0-9._:-]+"
    REQUEST_MIN: ClassVar[int] = 1
    WORK_KIND_MAX: ClassVar[int] = 128
    WORK_KIND_PATTERN: ClassVar[str] = r"\S+"
    COST_EUR_MIN: ClassVar[Decimal] = Decimal("0")
    COST_EUR_PLACES: ClassVar[int] = 2
    TURNS_MIN: ClassVar[int] = 0

    run_id: str = Field(description="The identifier of the run.")
    request: int = Field(description="The number of the request the run served.")
    work_kind: str = Field(description="The kind of work the run did.")
    cost_eur: Decimal = Field(description="What the run cost, in euros, with two decimals.")
    turns: int = Field(description="How many turns the agent took.")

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
            SERunCostInvalidRunId: When it is not a run identifier without space.
        """
        if (
            not isinstance(value, str)
            or len(value.strip()) > cls.RUN_ID_MAX
            or re.fullmatch(cls.RUN_ID_PATTERN, value.strip()) is None
        ):
            raise SERunCostInvalidRunId(
                f"Invalid run_id: {value!r}. "  # noqa: E501
                f"Must be a run identifier without space of at most {cls.RUN_ID_MAX} characters."
            )
        return value.strip()

    @field_validator("request", mode="before")
    def validate_request(cls, value: JsonValue) -> JsonValue:
        """Validate ``request``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The request number.

        Raises:
            SERunCostInvalidRequest: When it is not an integer of ``REQUEST_MIN`` or more.
        """
        if isinstance(value, bool) or not isinstance(value, int) or value < cls.REQUEST_MIN:
            raise SERunCostInvalidRequest(
                f"Invalid request: {value!r}. "  # noqa: E501
                f"Must be an integer of {cls.REQUEST_MIN} or more."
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
            SERunCostInvalidWorkKind: When it is not a kind of work without space.
        """
        if (
            not isinstance(value, str)
            or len(value.strip()) > cls.WORK_KIND_MAX
            or re.fullmatch(cls.WORK_KIND_PATTERN, value.strip()) is None
        ):
            raise SERunCostInvalidWorkKind(
                f"Invalid work_kind: {value!r}. "  # noqa: E501
                f"Must be a kind of work without space of at most {cls.WORK_KIND_MAX} characters."
            )
        return value.strip()

    @field_validator("cost_eur", mode="before")
    def validate_cost_eur(cls, value: JsonValue) -> Decimal:
        """Validate ``cost_eur``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            Decimal: The cost, as a ``Decimal``.

        Raises:
            SERunCostInvalidCostEur: When it is not a finite amount of ``COST_EUR_MIN`` or more, with at most
                ``COST_EUR_PLACES`` decimals.
        """
        message = (
            f"Invalid cost_eur: {value!r}. "  # noqa: E501
            f"Must be a finite amount of {cls.COST_EUR_MIN} or more with at most {cls.COST_EUR_PLACES} decimals."
        )
        if isinstance(value, bool) or not isinstance(value, (int, float, str, Decimal)):
            raise SERunCostInvalidCostEur(message)
        try:
            cost = Decimal(str(value).strip())
        except InvalidOperation as error:
            raise SERunCostInvalidCostEur(message) from error
        if not cost.is_finite() or cost < cls.COST_EUR_MIN or cost != round(cost, cls.COST_EUR_PLACES):
            raise SERunCostInvalidCostEur(message)
        return cost

    @field_validator("turns", mode="before")
    def validate_turns(cls, value: JsonValue) -> JsonValue:
        """Validate ``turns``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The turns.

        Raises:
            SERunCostInvalidTurns: When it is not an integer of ``TURNS_MIN`` or more.
        """
        if isinstance(value, bool) or not isinstance(value, int) or value < cls.TURNS_MIN:
            raise SERunCostInvalidTurns(
                f"Invalid turns: {value!r}. "  # noqa: E501
                f"Must be an integer of {cls.TURNS_MIN} or more."
            )
        return value
